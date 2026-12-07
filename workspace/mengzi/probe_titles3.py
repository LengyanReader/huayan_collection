# -*- coding: utf-8 -*-
"""Probe third-round Mengzi source titles."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'

TITLES = [
    '孟子注疏/題辭', '孟子/題辭', '孟子題辭解', '孟子注疏 (四庫全書本)/卷01上/題辭',
    '四書章句集注', '孟子集注', '四書集注/孟子', '四書章句集注/孟子',
    '論衡/卷三十', '論衡/卷30', '論衡',
    '孟子/序', '孟子 (四部叢刊本)/序',
]
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})
r = s.get('https://zh.wikisource.org/w/api.php', params={
    'action': 'query', 'format': 'json', 'titles': '|'.join(TITLES),
    'prop': 'info', 'redirects': '1',
}, timeout=60)
pages = r.json().get('query', {}).get('pages', {})
for pid, p in pages.items():
    print('%-34s %s' % (p.get('title'), 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length')))
