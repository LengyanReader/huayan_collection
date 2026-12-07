# -*- coding: utf-8 -*-
"""Search zh.wikisource for Mengzi-related page titles."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})

QUERIES = [
    '孟子題辭',
    '孟子序說',
    '刺孟',
    '孟子配享',
    '孟子節文',
    '鄒國公',
    '孟子集註',
]
for q in QUERIES:
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'list': 'search',
        'srsearch': q, 'srlimit': 12, 'srnamespace': 0,
    }, timeout=60)
    d = r.json()
    print('=' * 8, q)
    for it in d.get('query', {}).get('search', []):
        print('   %-46s len=%s' % (it['title'], it.get('size')))
