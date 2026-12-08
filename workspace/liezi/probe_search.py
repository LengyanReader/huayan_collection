# -*- coding: utf-8 -*-
"""Search wikisource for the exact titles of needed Liezi-related pages."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

QUERIES = [
    '隋書 經籍志 道家 列子',
    '舊唐書 經籍志 列子',
    '四庫全書總目 列子',
    '呂氏春秋 子列子',
    '朱子語類 列子',
    '尸子 列子貴虛',
    '顏氏家訓 列子',
    '十駕齋養新錄 列子',
    '全漢文 列子書錄',
    '張湛 列子序',
    '沖虛真人 天寶',
    '列子 張湛注',
]


def api(params, tries=5):
    for i in range(tries):
        try:
            r = sess.get(API, params=params, timeout=120)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(4 * (i + 1))
    return None


for q in QUERIES:
    d = api({'action': 'query', 'list': 'search', 'srsearch': q,
             'srlimit': 6, 'format': 'json', 'formatversion': '2'})
    print('##', q)
    if d:
        for h in d['query']['search']:
            print('   ', h['title'])
    time.sleep(3)
