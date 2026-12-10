# -*- coding: utf-8 -*-
"""Resolve redirects and inspect the 四庫本 春秋繁露 index page."""
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-dongzhongshu-research/0.1 (low-rate manual research)'

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

T = ['漢書/卷027上', '漢書/卷027中之上', '漢書/卷027中之下', '漢書/卷027下之上',
     '漢書/卷027下之下', '漢書/卷024上', '史記/卷121', '史記/卷028', '史記/卷024',
     '春秋繁露', '春秋繁露 (四庫全書本)', '春秋繁露 (四部叢刊本)']
r = sess.get(API, params={'action': 'query', 'titles': '|'.join(T), 'prop': 'info',
                          'redirects': '1', 'format': 'json', 'formatversion': '2'},
             timeout=180)
d = r.json()
for p in d['query']['pages']:
    print('%-46s len=%-8s %s' % (p['title'], p.get('length'), p.get('redirect') or ''))
print('redirects:', d['query'].get('redirects'))

# links on the 四庫本 index
for title in ['春秋繁露 (四庫全書本)', '春秋繁露', '春秋繁露 (四部叢刊本)']:
    r = sess.get(API, params={'action': 'parse', 'page': title, 'prop': 'links',
                              'format': 'json', 'formatversion': '2'},
                 timeout=180)
    try:
        links = [l['*'] for l in r.json()['parse']['links']]
    except Exception as e:
        print(title, 'ERR', e)
        continue
    print('\n%s -> %d links' % (title, len(links)))
    print(links[:40])
