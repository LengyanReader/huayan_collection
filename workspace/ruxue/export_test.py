# -*- coding: utf-8 -*-
"""Bulk fetch wikitext via MediaWiki Special:Export (one request, many pages)."""
import sys
import requests
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research; contact: repo owner)'
TITLES = ['孟子/梁惠王上', '荀子/勸學篇', '傳習錄/卷上']

r = requests.post('https://zh.wikisource.org/wiki/Special:Export',
                  data={'pages': '\n'.join(TITLES), 'curonly': '1'},
                  proxies=P, timeout=90, headers={'User-Agent': UA})
print('status', r.status_code, 'len', len(r.text), 'ctype', r.headers.get('content-type'))
print(r.text[:300].replace('\n', ' '))
if r.status_code == 200 and r.text.lstrip().startswith('<'):
    root = ET.fromstring(r.text)
    ns = {'mw': 'http://www.mediawiki.org/xml/export-0.11/'}
    for p in root.findall('mw:page', ns) or root.findall('page'):
        t = p.find('{http://www.mediawiki.org/xml/export-0.11/}title')
        if t is None:
            t = p.find('title')
        txt = p.find('.//{http://www.mediawiki.org/xml/export-0.11/}text')
        if txt is None:
            txt = p.find('.//text')
        print('PAGE', t.text if t is not None else '?', 'chars', len(txt.text or '') if txt is not None else 0)
