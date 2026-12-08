# -*- coding: utf-8 -*-
"""Probe three additional Liezi-related pages."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'
TITLES = ['古今偽書考/列子', '呂氏春秋 (四庫全書本)/卷17',
          '十駕齋養新錄/卷十四', '十駕齋養新錄/卷十六',
          '列子 (四庫全書本)', '沖虛至德真經四解']

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})
d = sess.get(API, params={'action': 'query', 'prop': 'info',
                          'titles': '|'.join(TITLES),
                          'format': 'json', 'formatversion': '2'},
             timeout=120).json()
for p in d['query']['pages']:
    print(('OK ' if 'missing' not in p else '-- '), p['title'], p.get('length', ''))
