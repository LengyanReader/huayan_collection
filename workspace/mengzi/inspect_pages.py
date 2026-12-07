# -*- coding: utf-8 -*-
"""Inspect stub pages and possible subpage indexes."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})


def get(title):
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'parse', 'format': 'json', 'page': title, 'prop': 'wikitext',
    }, timeout=60)
    d = r.json()
    if 'error' in d:
        return 'ERR ' + d['error'].get('info', '')
    return d['parse']['wikitext']['*']


for t in ['孟子注疏 (四庫全書本)/序', '孟子注疏 (四庫全書本)/卷01上',
          '四書章句集註', '論衡', '孟子字義疏證']:
    print('=' * 20, t)
    print(get(t)[:700])
