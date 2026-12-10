# -*- coding: utf-8 -*-
"""Check rendered text of 四庫/四部叢刊 pages and the 點校本 subpages."""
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
            print('  status', r.status_code)
        except Exception as e:
            print('  err', type(e).__name__)
        time.sleep(5 * (attempt + 1))
    return None


for title in ['春秋繁露 (四庫全書本)/卷01', '春秋繁露 (四部叢刊本)/卷第一']:
    d = get({'action': 'parse', 'page': title, 'prop': 'text', 'format': 'json',
             'formatversion': '2', 'disableeditsection': '1'})
    try:
        h = d['parse']['text']
        print('=' * 20, title, 'html', len(h))
        sys.stdout.write(h[:600].replace('\n', ' ') + '\n')
    except Exception as e:
        print(title, 'ERR', e, str(d)[:300])
    time.sleep(3)

for title in ['春秋繁露 (維基文庫點校本)/卷01', '春秋繁露 (維基文庫點校本)/卷1']:
    d = get({'action': 'query', 'prop': 'revisions', 'titles': title,
             'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
             'format': 'json', 'formatversion': '2'})
    p = d['query']['pages'][0]
    if p.get('missing'):
        print('MISS', title)
    else:
        c = p['revisions'][0]['slots']['main']['content']
        print('=' * 20, title, p['revisions'][0]['revid'], len(c))
        print(c[200:900].replace('\n', '\\n'))
    time.sleep(3)
