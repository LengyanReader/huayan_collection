# -*- coding: utf-8 -*-
"""Dump raw wikitext of the 春秋繁露 index pages (with retries)."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-dongzhongshu-research/0.1 (low-rate manual research)'

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def get(params, tries=6):
    for attempt in range(tries):
        try:
            r = sess.get(API, params=params, timeout=180)
            if r.status_code == 200:
                return r.json()
            print('  status', r.status_code)
        except Exception as e:
            print('  err', type(e).__name__)
        time.sleep(5 * (attempt + 1))
    return None


for title in ['春秋繁露 (四庫全書本)', '春秋繁露 (四部叢刊本)', '春秋繁露']:
    d = get({'action': 'query', 'prop': 'revisions', 'titles': title,
             'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
             'format': 'json', 'formatversion': '2'})
    p = d['query']['pages'][0]
    rev = p.get('revisions', [{}])[0]
    print('=' * 20, title, rev.get('revid'))
    print(rev.get('slots', {}).get('main', {}).get('content', '')[:2000])
    time.sleep(3)
