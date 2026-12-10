# -*- coding: utf-8 -*-
"""Probe zh.wikisource for Lü Dongbin related pages."""
import json
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = {'User-Agent': 'huayan_collection-lv-research/0.1 (low-rate manual research)'}


def api(params):
    params = dict(params, format='json')
    for attempt in range(4):
        try:
            r = requests.get(API, params=params, proxies=PROXY, headers=UA, timeout=40)
            if r.status_code == 200:
                return r.json()
            print('HTTP', r.status_code, params.get('srsearch') or params.get('titles'))
        except Exception as e:
            print('ERR', e)
        time.sleep(3)
    return None


QUERIES = ['呂洞賓', '呂巖', '純陽', '鍾呂', '靈寶畢法', '太乙金華宗旨',
           '呂祖', '金蓮正宗', '甘水仙源錄', '歷世真仙體道通鑑']

for q in QUERIES:
    data = api({'action': 'query', 'list': 'search', 'srsearch': q,
                'srlimit': 20, 'srnamespace': 0})
    print('===', q)
    if not data:
        continue
    for it in data.get('query', {}).get('search', []):
        print('   ', it['title'])
    time.sleep(2.5)

TITLES = ['宋史/卷457', '宋史/卷四百五十七', '能改齋漫錄/卷18', '能改齋漫錄/卷十八',
          '金蓮正宗記/卷一', '甘水仙源錄/卷一', '太乙金華宗旨', '全唐詩/卷858',
          '歷世真仙體道通鑑/卷45', '岳陽風土記', '鍾呂傳道集', '靈寶畢法',
          '呂祖志', '呂祖全書', '純陽帝君神化妙通紀', '純陽真人渾成集']
for t in TITLES:
    data = api({'action': 'query', 'titles': t, 'prop': 'info', 'redirects': 1})
    if not data:
        continue
    pages = data.get('query', {}).get('pages', {})
    for pid, p in pages.items():
        print('CHK', t, '->', p.get('title'), 'missing' if 'missing' in p else p.get('length'))
    time.sleep(2)
