# -*- coding: utf-8 -*-
"""Sample check: punctuation and structure of 漢書 56 / 春秋繁露 點校本 / 四庫本."""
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


def rev(title, n=1200):
    d = get({'action': 'query', 'prop': 'revisions', 'titles': title,
             'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
             'format': 'json', 'formatversion': '2'})
    p = d['query']['pages'][0]
    if p.get('missing'):
        print('MISS', title)
        return
    r0 = p['revisions'][0]
    c = r0['slots']['main']['content']
    print('=' * 20, title, r0['revid'], len(c))
    print(c[:n].replace('\n', '\\n'))


for t in ['漢書/卷056', '春秋繁露 (維基文庫點校本)', '春秋繁露 (四庫全書本)/卷01',
          '春秋繁露 (四部叢刊本)/卷第一']:
    rev(t)
    time.sleep(3)
