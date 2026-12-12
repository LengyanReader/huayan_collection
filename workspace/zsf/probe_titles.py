# -*- coding: utf-8 -*-
"""Probe specific candidate titles for the Zhang Sanfeng essay."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zsf-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '張三丰先生全集', '張三丰先生全集/卷1', '張三丰先生全集/卷2',
    '張三丰先生全集/卷3', '張三丰先生全集/卷4', '張三丰先生全集/卷5',
    '張三丰先生全集/卷6', '張三丰先生全集/卷7', '張三丰先生全集/卷8',
    '無根樹', '無根樹解', '大道論', '太極拳經', '太極拳小序',
    '明史/卷299', '武當福地總真集', '武當福地總真集/卷上',
    '武當福地總真集/卷中', '武當福地總真集/卷下', '武當紀勝集',
    '徐霞客遊記/遊太和山日記',
    '欽定古今圖書集成/方輿彙編/山川典/武當山部',
    '名山藏', '罪惟錄', '萬曆野獲編', '獻徵錄', '明實錄',
]

QUERIES = ['名山藏 張三丰', '罪惟錄 張三丰', '野獲編 張三丰',
           '獻徵錄 張三丰', '太岳太和山志', '大岳太和山志',
           '遇真宮', '張三丰 誥命', '三丰 道派']

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def api(params):
    for attempt in range(5):
        try:
            r = sess.get(API, params=params, timeout=90)
            if r.status_code == 200:
                return r.json()
            print('  status', r.status_code)
        except Exception as e:
            print('  err', type(e).__name__)
        time.sleep(5 * (attempt + 1))
    return None


print('--- exact titles ---')
for batch in [TITLES[i:i + 10] for i in range(0, len(TITLES), 10)]:
    d = api({'action': 'query', 'titles': '|'.join(batch), 'prop': 'info',
             'format': 'json', 'formatversion': '2'})
    if not d:
        continue
    for p in d['query']['pages']:
        print(('OK  ' if 'missing' not in p else 'MISS'), p['title'])
    time.sleep(3)

print('--- searches ---')
for q in QUERIES:
    d = api({'action': 'query', 'list': 'search', 'srsearch': q, 'srlimit': 8,
             'srnamespace': 0, 'format': 'json', 'formatversion': '2'})
    print('==', q)
    if d:
        for it in d['query']['search']:
            print('  -', it['title'])
    time.sleep(3)
