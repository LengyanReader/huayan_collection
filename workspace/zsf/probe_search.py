# -*- coding: utf-8 -*-
"""Probe zh.wikisource for Zhang Sanfeng related titles."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zsf-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

QUERIES = ['張三丰', '張三豐', '三丰', '三豐', '無根樹', '玄要篇',
           '大道論', '太和山', '武當', '太極拳', '張三丰先生全集',
           '三丰全集', '雲水集', '金丹直指', '歸真圖']

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

for q in QUERIES:
    print('==', q)
    for attempt in range(4):
        try:
            r = sess.get(API, params={
                'action': 'query', 'list': 'search', 'srsearch': q,
                'srlimit': 12, 'format': 'json', 'formatversion': '2',
                'srnamespace': 0}, timeout=90)
            if r.status_code != 200:
                print('  status', r.status_code)
                time.sleep(5)
                continue
            d = r.json()
            for it in d['query']['search']:
                print('  -', it['title'])
            break
        except Exception as e:
            print('  err', type(e).__name__)
            time.sleep(6)
    time.sleep(3)
