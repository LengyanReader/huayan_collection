# -*- coding: utf-8 -*-
"""Dump wikitext of 道德經 and the two stubs to read exact link targets."""
import sys
import requests
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research)'
NS = '{http://www.mediawiki.org/xml/export-0.11/}'
sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

pages = ['道德經', '老子河上公章句', '老子指歸', '老子注 (四庫全書本)']
r = sess.post('https://zh.wikisource.org/wiki/Special:Export',
              data={'pages': '\n'.join(pages), 'curonly': '1'}, timeout=180)
root = ET.fromstring(r.text)
for p in root.findall(NS + 'page'):
    title = p.findtext(NS + 'title')
    txt = p.find('.//' + NS + 'text').text or ''
    print('===== %s (%d chars) =====' % (title, len(txt)))
    print(txt[:1800])
    print()
