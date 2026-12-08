# -*- coding: utf-8 -*-
"""Dump index pages with retries."""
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


def dump(title):
    d = api({'action': 'parse', 'page': title, 'prop': 'wikitext|links',
             'format': 'json', 'formatversion': '2'})
    if not d:
        print('FAILED', title)
        return
    p = d.get('parse', {})
    print('=====', title, '=====')
    wt = p.get('wikitext', '')
    if isinstance(wt, dict):
        wt = wt.get('*', '')
    print(wt[:900])
    links = [l['*'] for l in p.get('links', [])]
    print('links:', links[:40])
    time.sleep(3)


for t in ('列子', '沖虛至德真經', '辨列子'):
    dump(t)
