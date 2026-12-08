# -*- coding: utf-8 -*-
"""Inspect Liezi chapter pages and resolve redirects."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def api(params, tries=6):
    for i in range(tries):
        try:
            r = sess.get(API, params=params, timeout=120)
            if r.status_code == 200:
                return r.json()
            print('  status', r.status_code)
        except Exception as e:
            print('  err', type(e).__name__)
        time.sleep(4 * (i + 1))
    return None


def text(title):
    d = api({'action': 'parse', 'page': title, 'prop': 'wikitext',
             'format': 'json', 'formatversion': '2'})
    wt = d['parse']['wikitext'] if d and 'parse' in d else None
    if isinstance(wt, dict):
        wt = wt.get('*', '')
    return wt


print('--- redirects ---')
d = api({'action': 'query', 'titles': '沖虛至德真經|辨列子',
         'redirects': 1, 'format': 'json', 'formatversion': '2'})
print([(r['from'], r['to']) for r in d['query'].get('redirects', [])])
time.sleep(3)

for name in ('天瑞篇', '黃帝篇'):
    t = text('列子/' + name)
    print('=====', name, len(t or ''))
    print((t or '')[:700])
    time.sleep(3)
