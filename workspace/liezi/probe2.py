# -*- coding: utf-8 -*-
"""Second-pass existence probe for Liezi source titles."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '列子 (四庫全書本)/卷1', '列子 (四庫全書本)/卷2',
    '列子 (四庫全書本)/卷3', '列子 (四庫全書本)/卷4',
    '列子 (四庫全書本)/卷5', '列子 (四庫全書本)/卷6',
    '列子 (四庫全書本)/卷7', '列子 (四庫全書本)/卷8',
    '列子集釋', '列子集釋/卷1', '列子集釋/附1', '列子集釋/附2',
    '議加文列庚桑為真人奏（天寶元年三月中書門下）',
    '欽定古今圖書集成/理學彙編/經籍典/列子部',
    '欽定四庫全書總目 (四庫全書本)/子部/卷146',
    '全漢文/卷三十七', '舊唐書/卷46', '隋書/卷34',
    '朱子語類/125', '尸子/卷上', '十駕齋養新錄/卷十八',
    '呂氏春秋/不二', '最錄列子', '辯列子', '古今偽書考',
    '子略/卷一', '郡齋讀書志/卷十一', '直齋書錄解題/卷九',
    '文獻通考/卷二百十一', '唐會要/卷050', '宋史/卷007',
    '宋史/卷205', '新唐書/卷059', '漢書/卷030',
    '舊唐書/卷047', '隋書/卷034', '列子/天瑞篇',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

for i in range(0, len(TITLES), 20):
    chunk = TITLES[i:i + 20]
    d = sess.get(API, params={
        'action': 'query', 'prop': 'info', 'titles': '|'.join(chunk),
        'format': 'json', 'formatversion': '2'}, timeout=120).json()
    for p in d['query']['pages']:
        print(('OK ' if 'missing' not in p else '-- '), p['title'], p.get('length', ''))
    time.sleep(3)
