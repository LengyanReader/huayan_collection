# -*- coding: utf-8 -*-
"""Probe candidate Liezi source titles on zh.wikisource."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '列子', '列子/天瑞', '列子/黃帝', '列子/周穆王', '列子/仲尼',
    '列子/湯問', '列子/力命', '列子/楊朱', '列子/說符',
    '沖虛至德真經', '沖虛至德真經/天瑞', '沖虛至德真經/黃帝',
    '列子注', '列子序', '列子書錄', '辨列子',
    '漢書/卷030', '漢書/卷三十', '隋書/卷034', '隋書/卷三十四',
    '舊唐書/卷047', '新唐書/卷059', '宋史/卷205', '宋史/卷二百五',
    '四庫全書總目/卷146', '四庫全書總目/卷一四六',
    '呂氏春秋/審己', '呂氏春秋/觀世', '尸子/廣澤',
    '唐會要/卷050', '舊唐書/卷009', '宋史/卷007',
    '朱子語類/卷125', '郡齋讀書志/卷十一', '直齋書錄解題/卷九',
    '文獻通考/卷二百十一', '通志/卷六十七',
    '古今偽書考', '子略/卷一', '考古質疑/卷三',
    '十駕齋養新錄/卷十四', '顏氏家訓/卷六',
    '莊子/逍遙遊', '莊子/應帝王', '莊子/讓王', '莊子/達生',
    '莊子/至樂', '莊子/田子方', '莊子/天下',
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
        print(('OK ' if 'missing' not in p else '-- '),
              p['title'], p.get('length', ''))
    time.sleep(3)
