# -*- coding: utf-8 -*-
"""Measure coverage of 春秋繁露 (維基文庫點校本) against 四庫本 volumes."""
import re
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
            r = sess.get(API, params=params, timeout=240)
            if r.status_code == 200:
                return r.json()
        except Exception as e:
            print('  err', type(e).__name__)
        time.sleep(5 * (attempt + 1))
    return None


def cjk(s):
    return len(re.findall(r'[\u4e00-\u9fff]', s))


titles = ['春秋繁露 (維基文庫點校本)/卷%02d' % i for i in range(1, 18)]
d = get({'action': 'query', 'prop': 'revisions', 'titles': '|'.join(titles),
         'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
         'format': 'json', 'formatversion': '2'})
pages = {p['title']: p for p in d['query']['pages']}
for t in titles:
    p = pages.get(t, {})
    if p.get('missing'):
        print('MISS', t)
        continue
    c = p['revisions'][0]['slots']['main']['content']
    print('%-34s rev=%-9s chars=%-6d cjk=%-5d' % (t, p['revisions'][0]['revid'],
                                                  len(c), cjk(c)))
