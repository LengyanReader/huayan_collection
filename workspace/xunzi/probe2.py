# -*- coding: utf-8 -*-
"""Probe raw wikitext samples and Internet Archive candidates."""
import json
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1 (low-rate manual research)'


def raw(title):
    s = requests.Session()
    s.proxies.update(PROXY)
    s.headers.update({'User-Agent': UA})
    r = s.get('https://zh.wikisource.org/w/index.php',
              params={'title': title, 'action': 'raw'}, timeout=120)
    return r.status_code, r.text


for t in ('荀子集解/卷一', '荀子集解/楊倞序', '荀子/勸學篇', '荀子 (四部叢刊本)/卷第一',
          '荀子/荀子序', '荀卿新書十二卷三十二篇'):
    code, txt = raw(t)
    print('===', t, code, len(txt))
    print(txt[:600].replace('\n', ' | '))
    time.sleep(1.5)

print('\n### IA search')
for q in ('荀子', '荀子集解', '荀子 楊倞', '荀子 纂圖互註'):
    try:
        r = requests.get('https://archive.org/advancedsearch.php',
                         params={'q': q, 'fl[]': ['identifier', 'title', 'year'],
                                 'rows': '30', 'page': '1', 'output': 'json'},
                         headers={'User-Agent': UA}, timeout=120)
        d = r.json()
        docs = d['response']['docs']
        print('===', q, len(docs))
        for x in docs[:25]:
            print('  %-34s %s' % (x.get('identifier'), str(x.get('title'))[:70]))
    except Exception as e:
        print('ERR', q, e)
    time.sleep(2)
