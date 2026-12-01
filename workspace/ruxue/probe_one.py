# -*- coding: utf-8 -*-
import sys, requests
sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research; contact: repo owner)'
r = requests.get('https://zh.wikisource.org/w/api.php',
                 params={'action': 'parse', 'format': 'json', 'formatversion': '2',
                         'page': '孟子/梁惠王上', 'prop': 'wikitext'},
                 proxies=P, timeout=60, headers={'User-Agent': UA})
print('status', r.status_code)
print('ctype', r.headers.get('content-type'))
print('len', len(r.text))
print(r.text[:400].replace('\n', ' '))
