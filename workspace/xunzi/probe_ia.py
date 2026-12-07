# -*- coding: utf-8 -*-
"""Probe Internet Archive for Xunzi editions (through local proxy)."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1 (low-rate manual research)'
S = requests.Session()
S.proxies.update(PROXY)
S.headers.update({'User-Agent': UA})

QUERIES = ['荀子', '荀子集解', '荀子 楊倞', '纂圖互註 荀子', '荀子 四部叢刊',
           'Xunzi', '荀卿']
for q in QUERIES:
    try:
        r = S.get('https://archive.org/advancedsearch.php',
                  params={'q': q, 'fl[]': ['identifier', 'title', 'year', 'mediatype'],
                          'rows': '40', 'page': '1', 'output': 'json'}, timeout=90)
        docs = r.json()['response']['docs']
        print('===', q, len(docs))
        for x in docs:
            print('  %-36s %-6s %s' % (x.get('identifier'), x.get('year'),
                                       str(x.get('title'))[:70]))
    except Exception as e:
        print('ERR', q, repr(e)[:160])
    time.sleep(2)
