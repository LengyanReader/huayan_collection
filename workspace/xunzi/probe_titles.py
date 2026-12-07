# -*- coding: utf-8 -*-
"""Probe titles for Xunzi-related primary texts (paced)."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1'
S = requests.Session()
S.proxies.update(PROXY)
S.headers.update({'User-Agent': UA})

QUERIES = [
    '讀荀 韓愈', '荀卿論 蘇軾', '辨荀子', '荀卿子通論 述學',
    '朱子語類 戰國漢唐諸子', '四庫全書總目 荀子', '風俗通義 荀卿',
    '韓詩外傳 荀卿', '說苑 荀卿', '戰國策 春申君 荀卿', '鹽鐵論 荀卿',
]
for q in QUERIES:
    for attempt in range(4):
        r = S.get('https://zh.wikisource.org/w/api.php',
                  params={'action': 'query', 'list': 'search', 'srsearch': q,
                          'srlimit': '12', 'srnamespace': '0',
                          'format': 'json', 'formatversion': '2'}, timeout=120)
        if r.status_code == 200:
            break
        print('  retry', r.status_code, q)
        time.sleep(8 * (attempt + 1))
    try:
        docs = r.json()['query']['search']
    except Exception:
        print('FAIL', q, r.status_code)
        continue
    print('===', q)
    for x in docs:
        print('  %-44s %s' % (x['title'], x.get('size')))
    time.sleep(4)
