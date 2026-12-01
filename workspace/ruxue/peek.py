# -*- coding: utf-8 -*-
"""Fetch one page's wikitext for format inspection."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research)'

page = sys.argv[1] if len(sys.argv) > 1 else '論語/學而第一'
params = {'action': 'parse', 'format': 'json', 'formatversion': '2',
          'page': page, 'prop': 'wikitext'}
r = requests.get(API, params=params, proxies=PROXY, timeout=40,
                 headers={'User-Agent': UA})
d = r.json()
if 'error' in d:
    print('ERROR', d['error'])
else:
    wt = d['parse']['wikitext']
    print('TITLE:', d['parse']['title'], 'len=', len(wt))
    print(wt[:1500])
