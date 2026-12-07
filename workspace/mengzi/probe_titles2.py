# -*- coding: utf-8 -*-
"""Probe second-round Mengzi source titles."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'

TITLES = [
    '孟子注疏 (四庫全書本)/序', '孟子注疏/序', '孟子注疏/卷一', '孟子注疏/卷01',
    '孟子注疏 (四庫全書本)/卷01', '孟子注疏 (四庫全書本)/卷01上',
    '四書章句集注/孟子序說', '四書章句集注/孟子集注序說', '孟子集注/序',
    '論衡/刺孟', '論衡/卷第三十', '論衡/卷30 刺孟',
    '明史/卷139', '明史/卷五十', '明史/卷050',
    '孟子字義疏證', '孟子正義/序',
    '漢書/卷036', '漢書/卷062',
]
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})
for i in range(0, len(TITLES), 10):
    batch = TITLES[i:i + 10]
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'titles': '|'.join(batch),
        'prop': 'info', 'redirects': '1',
    }, timeout=60)
    data = r.json()
    pages = data.get('query', {}).get('pages', {})
    for pid, p in pages.items():
        print('%-30s %s' % (p.get('title'), 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length')))
