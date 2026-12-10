# -*- coding: utf-8 -*-
"""Probe candidate wikisource titles for the Dong Zhongshu project."""
import sys

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-dongzhongshu-research/0.1 (low-rate manual research)'

TITLES = [
    '漢書/卷056', '漢書/卷56', '漢書/卷006', '漢書/卷030', '漢書/卷088',
    '漢書/卷024上', '漢書/卷022', '漢書/卷027上', '漢書/卷027中之上',
    '漢書/卷027中之下', '漢書/卷027下之上', '漢書/卷027下之下',
    '史記/卷121', '史記/卷028', '史記/卷024',
    '春秋繁露', '春秋繁露 (四庫全書本)', '春秋繁露 (四部叢刊本)',
    '春秋繁露/卷1', '春秋繁露/卷一', '春秋繁露義證',
    '論衡/本性篇', '論衡/案書篇', '論衡/卷03', '論衡/卷29',
    '朱子語類/137', '朱子語類/卷137',
    '欽定四庫全書總目 (四庫全書本)/經部/卷29',
    '欽定四庫全書總目 (四庫全書本)/經部/卷30',
    '四庫全書總目/卷29', '四庫全書總目/卷30',
    '漢書/卷058', '漢書/卷062', '漢書/卷075', '漢書/卷081',
    '通志/卷063', '文獻通考/卷182', '文獻通考/卷二百八十二',
    '郡齋讀書志/卷一', '直齋書錄解題/卷三',
    '漢書/卷099上', '漢書/卷099下',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

for i in range(0, len(TITLES), 20):
    batch = TITLES[i:i + 20]
    r = sess.get(API, params={'action': 'query', 'titles': '|'.join(batch),
                              'prop': 'info', 'format': 'json',
                              'formatversion': '2'}, timeout=180)
    d = r.json()
    for p in d.get('query', {}).get('pages', []):
        if p.get('missing'):
            print('MISS %s' % p['title'])
        else:
            print('OK   %-52s len=%s' % (p['title'], p.get('length')))
