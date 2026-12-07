# -*- coding: utf-8 -*-
"""Probe 列女傳 (孟母) and check 孟子註疏/卷01 and 尊孟辨 stub."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})

for q in ('孟母', '列女傳 母儀'):
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'list': 'search',
        'srsearch': q, 'srlimit': 10, 'srnamespace': 0}, timeout=60)
    print('=' * 6, q)
    for it in r.json().get('query', {}).get('search', []):
        print('   %-44s len=%s' % (it['title'], it.get('size')))

for t in ['孟子註疏/卷01', '孟子註疏/卷14', '列女傳/卷一', '列女傳 (四庫全書本)/卷1',
          '尊孟辨 (四庫全書本)/原序', '孟子註疏/孟子注疏題辭解']:
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'titles': t, 'prop': 'info'}, timeout=60)
    p = list(r.json()['query']['pages'].values())[0]
    print('%-40s %s' % (t, 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length')))
