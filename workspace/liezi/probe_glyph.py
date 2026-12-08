# -*- coding: utf-8 -*-
"""Inspect the wikitext of the Siku Liezi volumes around missing glyphs."""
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


def api(params, tries=6):
    for i in range(tries):
        try:
            r = sess.get(API, params=params, timeout=120)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(4 * (i + 1))
    return None


for n, needle in ((4, '仲'), (8, '符第'), (5, '湯問第')):
    title = '列子 (四庫全書本)/卷%d' % n
    d = api({'action': 'parse', 'page': title, 'prop': 'wikitext',
             'format': 'json', 'formatversion': '2'})
    wt = d['parse']['wikitext'] if d else ''
    if isinstance(wt, dict):
        wt = wt.get('*', '')
    i = wt.find(needle)
    print('===== 卷%d  len=%d  @%d' % (n, len(wt), i))
    print(repr(wt[max(0, i - 120):i + 120]))
    time.sleep(3)
