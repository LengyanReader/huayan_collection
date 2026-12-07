# -*- coding: utf-8 -*-
"""Second probe round: fixed title formats + search for 道德經 subpages."""
import sys
import time
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research)'

TITLES = [
    '舊唐書/卷24', '舊唐書/卷9', '舊唐書/卷5', '明史/卷50', '莊子/天下',
    '荀子/天論篇', '論衡 (四庫全書本)/卷7', '論衡 (四庫全書本)/卷24',
    '列仙傳/卷1', '神仙傳/卷1', '經典釋文/序錄', '朱子語類/卷125',
    '弘明集/卷1', '全後漢文/卷62', '道德經/第一章', '道德經/上篇', '道德經/下篇',
    '道德經/01', '王弼老子注', '老子王弼注', '道德經注', '河上公章句',
    '史記/卷63', '漢書/卷62', '漢書/卷30',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def q(title):
    for attempt in range(3):
        try:
            r = sess.get('https://zh.wikisource.org/w/api.php',
                         params={'action': 'query', 'format': 'json', 'titles': title,
                                 'redirects': '1', 'prop': 'info'}, timeout=40)
            if r.status_code != 200:
                time.sleep(4 + attempt * 4)
                continue
            return r.json()
        except Exception:
            time.sleep(4 + attempt * 4)
    return None


for title in TITLES:
    data = q(title)
    if not data:
        print('FAIL   %s' % title)
        continue
    for pid, p in data.get('query', {}).get('pages', {}).items():
        if pid == '-1':
            print('MISS   %s' % title)
        else:
            print('OK     %-34s -> %-34s %7s bytes' % (title, p.get('title'), p.get('length')))
    time.sleep(1.2)

print('--- search 道德經 第一章 ---')
r = sess.get('https://zh.wikisource.org/w/api.php',
             params={'action': 'query', 'format': 'json', 'list': 'search',
                     'srsearch': '道德經 第一章 道可道', 'srlimit': 10}, timeout=40)
for hit in r.json().get('query', {}).get('search', []):
    print('%8d  %s' % (hit['size'], hit['title']))
time.sleep(2)

print('--- prefix 道德經/ ---')
r = sess.get('https://zh.wikisource.org/w/api.php',
             params={'action': 'query', 'format': 'json', 'list': 'allpages',
                     'apprefix': '道德經/', 'aplimit': 30}, timeout=40)
for hit in r.json().get('query', {}).get('allpages', []):
    print(hit['title'])
