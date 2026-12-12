# -*- coding: utf-8 -*-
"""Round-2 probe: Song/Yuan miscellanies and Yitu scholarship."""
import json
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-cc-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '邵氏聞見錄', '邵氏聞見錄/卷一', '邵氏聞見錄/卷1',
    '朱子語類/卷65', '朱子語類/卷六十五',
    '續資治通鑑長編/卷009', '續資治通鑑長編/卷九',
    '易數鉤隱圖', '易圖明辨', '易圖明辨/卷一', '易圖明辨/卷1',
    '皇朝文鑑', '華山志', '太華山志',
    '鶴林玉露/卷一', '鶴林玉露/卷1',
    '齊東野語/卷一', '齊東野語/卷1',
    '老學庵筆記/卷一', '老學庵筆記/卷1',
    '貴耳集/卷上', '貴耳集/卷下',
    '青箱雜記/卷二', '青箱雜記/卷三',
    '湘山野錄/卷中', '湘山野錄/卷下',
    '澠水燕談錄/卷一', '澠水燕談錄/卷1',
    '能改齋漫錄/卷一', '東坡志林/卷一',
    '河南程氏遺書', '二程集',
    '張子全書', '張載集',
    '蘇軾文集', '欒城集',
    '宋史/卷427', '宋史/卷428', '宋史/卷429', '宋史/卷430', '宋史/卷431', '宋史/卷432',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

found, missing = [], []
for i in range(0, len(TITLES), 20):
    batch = TITLES[i:i + 20]
    r = sess.get(API, params={
        'action': 'query', 'prop': 'revisions', 'rvprop': 'ids|size',
        'titles': '|'.join(batch), 'format': 'json', 'formatversion': '2',
        'redirects': '1'}, timeout=120)
    d = r.json()
    for p in d['query']['pages']:
        if p.get('missing'):
            missing.append(p['title'])
        else:
            rev = p['revisions'][0]
            found.append((p['title'], rev['size'], rev['revid']))
print('FOUND %d' % len(found))
for t, s, rid in found:
    print('  %-28s %7d  rev %s' % (t, s, rid))
print('MISSING', len(missing), '|', '; '.join(missing))
