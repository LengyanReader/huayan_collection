# -*- coding: utf-8 -*-
"""Probe zh.wikisource for Xunzi page titles (read-only)."""
import json
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'


def api(params):
    s = requests.Session()
    s.proxies.update(PROXY)
    s.headers.update({'User-Agent': UA})
    p = {'format': 'json', 'formatversion': '2'}
    p.update(params)
    r = s.get(API, params=p, timeout=120)
    r.raise_for_status()
    return r.json()


def allpages(prefix):
    d = api({'action': 'query', 'list': 'allpages', 'apprefix': prefix,
             'aplimit': '200', 'apnamespace': '0'})
    return [x['title'] for x in d.get('query', {}).get('allpages', [])]


def search(q, limit=20):
    d = api({'action': 'query', 'list': 'search', 'srsearch': q,
             'srlimit': str(limit), 'srnamespace': '0'})
    return [(x['title'], x.get('size')) for x in d.get('query', {}).get('search', [])]


for pfx in ('荀子/', '荀子集解', '荀子注', '荀子 (', '孫卿', '荀卿'):
    print('=== prefix', pfx)
    for t in allpages(pfx)[:80]:
        print('  ', t)

for q in ('荀子 勸學', '荀子集解 王先謙', '荀子 楊倞 注', '荀卿子通論 汪中',
          '讀荀 韓愈', '孫卿書錄 劉向'):
    print('=== search', q)
    for t, sz in search(q):
        print('  %-40s %s' % (t, sz))
