# -*- coding: utf-8 -*-
"""Probe zh.wikisource for Chen Tuan source pages (existence + size)."""
import json
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-cc-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '宋史/卷457',
    '宋史/卷206',
    '東都事略/卷118',
    '續資治通鑑長編/卷9',
    '太華希夷志',
    '太華希夷志/卷上',
    '太華希夷志/卷下',
    '正易心法',
    '正易心法註',
    '陰真君還丹歌註',
    '龍圖序',
    '邵氏聞見錄/卷7',
    '邵氏聞見錄/卷07',
    '歷世真仙體道通鑑/卷47',
    '青箱雜記',
    '澠水燕談錄',
    '玉壺清話',
    '湘山野錄',
    '齊東野語',
    '鶴林玉露',
    '貴耳集',
    '老學庵筆記',
    '東坡志林',
    '能改齋漫錄',
    '朱子語類/卷065',
    '宋元學案/卷009',
    '易圖通變',
    '周易圖',
    '遵生八箋',
    '華嶽志',
    '五代史補',
    '澠水燕談錄/卷4',
    '澠水燕談錄/卷四',
    '青箱雜記/卷1',
    '青箱雜記/卷一',
    '玉壺清話/卷1',
    '玉壺清話/卷一',
    '湘山野錄/卷上',
    '貴耳集/卷中',
    '鶴林玉露/卷2',
    '鶴林玉露/卷二',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

found, missing = [], []
for i in range(0, len(TITLES), 20):
    batch = TITLES[i:i + 20]
    r = sess.get(API, params={
        'action': 'query', 'prop': 'revisions', 'rvprop': 'ids|size|timestamp',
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
    print('  %-36s %7d  rev %s' % (t, s, rid))
print('MISSING %d' % len(missing))
for t in missing:
    print('  ', t)
json.dump({'found': found, 'missing': missing},
          open('probe.json', 'w', encoding='utf-8', newline='\n'),
          ensure_ascii=False, indent=1)
