# -*- coding: utf-8 -*-
"""Second probe: titles for seals, criticism, drama, and Buddhist polemic."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = {'User-Agent': 'huayan_collection-lv-research/0.1 (low-rate manual research)'}


def search(q, limit=12):
    try:
        r = requests.get(API, params={'action': 'query', 'list': 'search', 'srsearch': q,
                                      'srlimit': limit, 'srnamespace': 0, 'format': 'json'},
                         proxies=PROXY, headers=UA, timeout=40)
        if r.status_code != 200:
            print('HTTP', r.status_code, q)
            return []
        return [x['title'] for x in r.json().get('query', {}).get('search', [])]
    except Exception as e:
        print('ERR', e)
        return []


for q in ['孚佑帝君', '純陽演正警化', '呂祖志', '黃粱夢', '邯鄲記',
          '飛劍斬黃龍', '呂洞賓 夷堅志', '呂洞賓 四庫', '呂祖全書 序']:
    print('===', q)
    for t in search(q):
        print('   ', t)
    time.sleep(4)
