# -*- coding: utf-8 -*-
import sys, requests, json
sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research)'
for q in ['保天下者 匹夫', '正始 日知錄', '王道之三綱']:
    r = requests.get('https://zh.wikisource.org/w/api.php',
                     params={'action': 'query', 'format': 'json', 'formatversion': '2',
                             'list': 'search', 'srsearch': q, 'srlimit': '6'},
                     proxies=P, timeout=60, headers={'User-Agent': UA})
    print('==', q, r.status_code)
    if r.status_code == 200:
        for it in r.json().get('query', {}).get('search', []):
            print('  ', it['title'])
    else:
        print(r.text[:100])
