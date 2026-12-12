# -*- coding: utf-8 -*-
"""Round-3 probe: transmission genealogy and Yixue texts."""
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-cc-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '宋史/卷435', '宋史/卷431', '宋史/卷442', '宋史/卷459', '宋史/卷458',
    '邵氏聞見錄/卷七', '邵氏聞見錄/卷十七', '邵氏聞見錄/卷十八',
    '太極圖說', '通書', '周易本義', '易學啟蒙', '擊壤集',
    '朱子語類/卷094', '朱子語類/卷一百五', '朱子語類/卷六七',
    '鶴林玉露/卷十一', '鶴林玉露/卷十六',
    '郡齋讀書志', '直齋書錄解題',
    '易圖明辨/卷二', '易圖明辨/卷三',
    '皇朝文鑑/卷085', '皇朝文鑑/卷八十五',
    '洞天福地岳瀆名山記', '雲笈七籤',
    '宋史/卷205', '宋史/卷202',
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
    for p in r.json()['query']['pages']:
        if p.get('missing'):
            missing.append(p['title'])
        else:
            rev = p['revisions'][0]
            found.append((p['title'], rev['size'], rev['revid']))
print('FOUND %d' % len(found))
for t, s, rid in found:
    print('  %-28s %7d  rev %s' % (t, s, rid))
print('MISSING', len(missing), '|', '; '.join(missing))
