# -*- coding: utf-8 -*-
"""Fetch Mengzi source texts from zh.wikisource.org via Special:Export.

Same mechanism as workspace/kongzi/fetch_sources.py. Wikisource is a *digital
surrogate* only; the article cites the underlying editions and records the
surrogate URL, revid and access date.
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
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'

PAGES = [
    # 《孟子》白文十四篇（底本層）
    ('mengzi_lianghuiwang_shang', '孟子/梁惠王上'),
    ('mengzi_lianghuiwang_xia', '孟子/梁惠王下'),
    ('mengzi_gongsunchou_shang', '孟子/公孫丑上'),
    ('mengzi_gongsunchou_xia', '孟子/公孫丑下'),
    ('mengzi_tengwengong_shang', '孟子/滕文公上'),
    ('mengzi_tengwengong_xia', '孟子/滕文公下'),
    ('mengzi_lilou_shang', '孟子/離婁上'),
    ('mengzi_lilou_xia', '孟子/離婁下'),
    ('mengzi_wanchang_shang', '孟子/萬章上'),
    ('mengzi_wanchang_xia', '孟子/萬章下'),
    ('mengzi_gaozi_shang', '孟子/告子上'),
    ('mengzi_gaozi_xia', '孟子/告子下'),
    ('mengzi_jinxin_shang', '孟子/盡心上'),
    ('mengzi_jinxin_xia', '孟子/盡心下'),
    # 史傳與目錄（西漢至唐初傳承層）
    ('shiji_mengzi_xunqing', '史記 (維基文庫點校本)/卷074'),
    ('hanshu_yiwenzhi', '漢書/卷030'),
    ('suishu_jingjizhi_3', '隋書 (四庫全書本)/卷34'),
    # 制度性形象：唐贈、宋封配享、明罷配享與節文
    ('jiutangshu_liyi_4', '舊唐書/卷24'),
    ('songshi_lizhi_8', '宋史/卷105'),
    ('mingshi_lizhi_4', '明史/卷50'),
    ('mingshi_qiantang', '明史/卷139'),
    # 注疏層：趙岐題辭、孫奭疏（抽樣一卷）、朱子序說與讀法
    ('mengzi_zhushu_tici', '孟子註疏/孟子注疏題辭解'),
    ('mengzi_zhushu_juan01', '孟子註疏/卷01'),
    ('sishu_mengzi_xushuo', '四書章句集註/孟子序說'),
    ('sishu_dufa', '四書章句集註/讀論語孟子法'),
    # 後世評論與傳記材料
    ('lunheng_cimeng', '論衡 (四庫全書本)/卷10'),
    ('hanyu_yuandao', '原道'),
    ('dai_zhen_mengzi', '孟子字義疏證'),
    ('lienvzhuan_juan1', '列女傳/卷1'),
    ('zouxian_mengzimiao_bei', '鄒縣重修亞聖孟子廟碑'),
    # 戰國秦漢的批評層
    ('xunzi_feishierzi', '荀子/非十二子篇'),
    ('hanfeizi_xianxue', '韓非子/顯學'),
]


def clean(wt):
    """Wikitext -> plain text.

    Content-bearing templates must not be dropped (see kongzi/fetch_sources.py:
    the 點校本 wraps proper names in {{專|名字}}).  {{另|原文|校改}} keeps the
    first argument; other single-line templates keep their last argument;
    block templates and templates with newlines or named params are removed.
    """
    t = wt
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{([^{}|]*)\}-', r'\1', t)

    def _tmpl(m):
        body = m.group(1)
        if '\n' in body or '=' in body:
            return ''
        name, sep, rest = body.partition('|')
        name = name.strip()
        if not sep:
            return ''
        if name in ('wikipedia', 'wikisource', 'commons', 'header', 'header2', '專用'):
            return ''
        if name in ('另', '另2'):
            return rest.split('|')[0]
        parts = [p for p in rest.split('|') if p.strip()]
        return parts[-1] if parts else ''

    for _ in range(4):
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
    return t.replace('&nbsp;', ' ')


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
        print('RECLEAN %-30s %7d chars' % (key, len(ct)))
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
    for i in range(0, len(todo), 10):
        batch = todo[i:i + 10]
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
            time.sleep(20)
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
                print('MISS %-30s %s' % (key, title))
                continue
            wt, rev = got[title]
            if not wt:
                print('EMPTY %-29s %s' % (key, title))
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
            print('OK  %-30s %-30s %6d chars' % (key, title, len(ct)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(2)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
