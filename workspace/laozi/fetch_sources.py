# -*- coding: utf-8 -*-
"""Fetch Laozi source texts from zh.wikisource.org via Special:Export.

Wikisource is a *digital surrogate* only; the article cites the underlying
editions and records the surrogate URL, revid and access date.
"""
import sys
import os
import re
import json
import time
import datetime
import requests
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')

PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research; contact: repo owner)'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'

PAGES = [
    # 白文與版本系統（底本層）
    ('laozi_huijiao', '老子 (匯校版)'),
    ('laozi_wangbi', '道德經 (王弼本)'),
    ('laozi_heshang_shang', '老子河上公章句/上'),
    ('laozi_heshang_de', '老子河上公章句/德經'),
    ('laozi_xianger', '老子想爾注'),
    ('laozi_boshu_jiaoben', '老子 (帛書校勘版)'),
    ('laozi_boshu_jia', '老子 (帛書甲本)'),
    ('laozi_boshu_yi', '老子 (帛書乙本)'),
    ('laozi_guben', '道德經古本篇'),
    ('laozi_daozang', '道德真經'),
    ('guodian_laozi', '郭店楚墓竹簡'),
    ('laozi_zhigui_1', '老子指歸/卷1'),
    # 史傳、目錄、思想史脈絡（秦漢至唐）
    ('shiji_laozi', '史記 (維基文庫點校本)/卷063'),
    ('shiji_kongzi', '史記 (維基文庫點校本)/卷047'),
    ('shiji_taishigong', '史記 (維基文庫點校本)/卷130'),
    ('hanshu_yiwenzhi', '漢書/卷030'),
    ('suishu_jingjizhi_3', '隋書 (四庫全書本)/卷34'),
    ('liji_zengziwen', '禮記/曾子問'),
    # 戰國秦漢的引用與批評
    ('zhuangzi_tianxia', '莊子/天下'),
    ('xunzi_tianlun', '荀子/天論篇'),
    ('hanfei_jielao', '韓非子/解老'),
    ('hanfei_yulao', '韓非子/喻老'),
    ('huainanzi_daoying', '淮南子/道應訓'),
    ('hanyu_yuandao', '原道'),
    ('zhuzi_yulei_125', '朱子語類/125'),
    # 宗教化的傳記與經典
    ('laoziming', '老子銘'),
    ('liexianzhuan_shang', '列仙傳 (四庫全書本)/卷上'),
    ('shenxianzhuan_1', '神仙傳/卷一'),
    ('weishu_shilao', '魏書/卷114'),
    ('youlongzhuan', '猶龍傳'),
    ('taishang_hunyuan', '太上混元老子史略'),
    ('qingjingjing', '太上老君說常清靜經'),
    ('ganyingpian', '太上感應篇'),
    # 國家祀典與科舉（唐至明）
    ('jiutangshu_liyi_4', '舊唐書/卷24'),
    ('jiutangshu_xuanzong', '舊唐書/卷9'),
    ('xintangshu_xuanju', '新唐書/卷044'),
    ('tanghuiyao_50', '唐會要/卷050'),
    ('songshi_lizhi_8', '宋史/卷105'),
    ('songshi_zhenzong', '宋史/卷008'),
    ('mingshi_lizhi_4', '明史/卷50'),
    # 注本與御注（詮釋層）
    ('tang_xuanzong_zhu', '唐玄宗御註道德真經'),
    ('song_huizong_zhu', '宋徽宗御解道德真經'),
    ('ming_taizu_zhu', '大明太祖高皇帝御註道德真經'),
    ('hanshan_shang', '老子道德經註/上篇'),
    ('hanshan_xia', '老子道德經註/下篇'),
    ('jiaohong_1', '老子翼/卷一'),
    ('wangfuzhi_yan', '船山遺書/老子衍'),
    # 化胡說與釋老並論、金元全真
    ('houhanshu_xiangkai', '後漢書/卷30下'),
    ('yuanshi_shilao', '元史/卷202'),
]

DROP_NAMED = {
    'SK notes', 'SKchar', 'SKQS header', 'SKQS', 'Header', 'versions',
    '道德真经注', 'PD-old', 'YL', 'wikipedia', 'wikisource', 'commons',
    'header', 'header2', '專用',
}


def clean(wt):
    """Wikitext -> plain text (content-bearing templates preserved)."""
    t = wt
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{([^{}|]*)\}-', r'\1', t)

    def _tmpl(m):
        body = m.group(1)
        if '\n' in body:
            return ''
        name, sep, rest = body.partition('|')
        name = name.strip()
        if name in DROP_NAMED:
            return ''
        if not sep:
            return ''
        if name in ('另', '另2'):
            return rest.split('|')[0]
        parts = [p for p in rest.split('|') if p.strip()]
        return parts[-1] if parts else ''

    for _ in range(5):
        new = re.sub(r'\{\{([^{}]*)\}\}', _tmpl, t)
        if new == t:
            break
        t = new
    t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = re.sub(r'〔\d+〕', '', t)
    t = re.sub(r'#\d+', '', t)
    t = t.replace('&nbsp;', ' ')
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t


def reclean():
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8'))
    for key in sorted(manifest):
        wp = os.path.join(OUT, key + '.wiki.txt')
        if not os.path.exists(wp):
            print('SKIP', key)
            continue
        wt = open(wp, encoding='utf-8').read()
        ct = clean(wt)
        open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8').write(ct)
        manifest[key]['chars'] = len(ct)
        print('RECLEAN %-28s %7d chars' % (key, len(ct)))
    json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('recleaned', len(manifest))


def main():
    if '--reclean' in sys.argv:
        reclean()
        return
    force = '--force' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8')) if os.path.exists(mpath) else {}
    todo = [(k, t) for k, t in PAGES if force or k not in manifest]
    print('todo:', len(todo))
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    for i in range(0, len(todo), 6):
        batch = todo[i:i + 6]
        titles = [t for _, t in batch]
        try:
            r = sess.post('https://zh.wikisource.org/wiki/Special:Export',
                          data={'pages': '\n'.join(titles), 'curonly': '1'},
                          timeout=180)
        except Exception as e:
            print('BATCH ERR %s' % e)
            continue
        if r.status_code != 200 or not r.text.lstrip().startswith('<'):
            print('BATCH %d status=%s %s' % (i, r.status_code, r.text[:120]))
            time.sleep(25)
            continue
        root = ET.fromstring(r.text)
        got = {}
        for p in root.findall(NS + 'page'):
            title = p.findtext(NS + 'title')
            txt = p.find('.//' + NS + 'text')
            rev = p.findtext(NS + 'revision/' + NS + 'id')
            got[title] = (txt.text if txt is not None and txt.text else '', rev)
        for key, title in batch:
            if title not in got:
                print('MISS %-28s %s' % (key, title))
                continue
            wt, rev = got[title]
            if not wt:
                print('EMPTY %-27s %s' % (key, title))
                continue
            ct = clean(wt)
            open(os.path.join(OUT, key + '.wiki.txt'), 'w', encoding='utf-8').write(wt)
            open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8').write(ct)
            manifest[key] = {
                'title': title,
                'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
                'revid': rev,
                'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
                'chars': len(ct),
            }
            print('OK  %-28s %-30s %6d chars' % (key, title, len(ct)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(3)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
