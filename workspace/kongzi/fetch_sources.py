# -*- coding: utf-8 -*-
"""Fetch Kongzi source texts from zh.wikisource.org via Special:Export.

Same mechanism as workspace/ruxue/fetch_sources.py: one POST per batch,
raw wikitext + cleaned plain text + manifest with revid/hash metadata.
Wikisource is a *digital surrogate* only; the article cites the underlying
editions and records surrogate URL + access date.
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
UA = 'huayan_collection-kongzi-research/0.1 (low-rate manual research; contact: repo owner)'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'

PAGES = [
    # 史記：孔子世家、仲尼弟子列傳、儒林列傳（西漢整合層）
    ('shiji_kongzi_shijia_dj', '史記 (維基文庫點校本)/卷047'),
    ('shiji_zhongni_dizi_dj', '史記 (維基文庫點校本)/卷067'),
    ('shiji_ru_lin_dj', '史記 (維基文庫點校本)/卷121'),
    # 左傳：定公、哀公（春秋人物層；經文隨傳並存）
    ('zuozhuan_ding', '春秋左氏傳/定公'),
    ('zuozhuan_ai', '春秋左氏傳/哀公'),
    # 國語：魯語（孔子言行旁證）
    ('guoyu_luyu_xia', '國語/卷05'),
    # 禮記：檀弓上下（孔子卒與弟子喪禮）
    ('liji_tangong_shang', '禮記/檀弓上'),
    ('liji_tangong_xia', '禮記/檀弓下'),
    # 孔子家語（後世材料層，僅取樣）
    ('kongzi_jiayu_01', '孔子家語/卷一'),
    # 隋書經籍志（目錄與傳承）
    ('suishu_jingjizhi_1', '隋書 (四庫全書本)/卷32'),
    # 論語注疏（何晏集解、邢昺疏：注疏層）
    ('lunyu_zhushu_01', '論語注疏 (四庫全書本)/卷01'),
    ('lunyu_zhushu_01_c', '論語註疏/序'),
    ('chunqiu_ai', '春秋經/哀公'),
    ('kongzi_jiayu_ssl_01', '孔子家語 (四部叢刊本)/卷第一'),
    # 漢書藝文志（論語類著錄）
    ('hanshu_yiwenzhi', '漢書/卷030'),
    # 唐代追贈、宋代加諡（制度性形象層）
    ('jiutangshu_liyi', '舊唐書/卷24'),
    ('songshi_lizhi', '宋史/卷105'),
    # 孔門後學
    ('mengzi_tengwengong_xia', '孟子/滕文公下'),
]


def clean(wt):
    """Wikitext -> plain text.

    Content-bearing templates must not be dropped: the 點校本 wraps every
    proper name in {{專|名字}}, so deleting all templates would silently
    erase names from the snapshot (observed 2026-12-02: 「德行：，，，。」).
    Rules: {{另|原文|校改}} keeps the first argument; other single-line
    templates keep their last argument; block templates (header2, wikipedia,
    sister-project boxes) and any template with newline or named params are
    removed.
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
    return t.replace('&nbsp;', ' ')


def reclean():
    """Rebuild every .txt from the stored .wiki.txt with the current cleaner."""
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
    for i in range(0, len(todo), 15):
        batch = todo[i:i + 15]
        titles = [t for _, t in batch]
        try:
            r = sess.post('https://zh.wikisource.org/wiki/Special:Export',
                          data={'pages': '\n'.join(titles), 'curonly': '1'},
                          timeout=120)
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
        time.sleep(3)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
