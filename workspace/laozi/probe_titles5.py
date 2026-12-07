# -*- coding: utf-8 -*-
"""Probe retries / extra titles."""
import sys
import time
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research)'
sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

TITLES = [
    '新唐書/卷44', '宋史/卷8', '道德經 (敦煌寫本)', '老子 (北大漢簡本)',
    '後漢書/卷30下', '後漢書/卷30', '元史/卷202', '老子道德經註/上篇',
    '老子道德經註/下篇', '道德真經註 (四庫全書本)', '老子翼/卷一',
    '正統道藏', '混元聖紀/卷一',
]
for t in TITLES:
    ok = False
    for a in range(3):
        try:
            r = sess.get('https://zh.wikisource.org/w/api.php',
                         params={'action': 'query', 'format': 'json', 'titles': t,
                                 'redirects': '1', 'prop': 'info'}, timeout=40)
            if r.status_code == 200:
                d = r.json()
                ok = True
                break
        except Exception:
            pass
        time.sleep(4 + a * 4)
    if not ok:
        print('FAIL   %s' % t)
        continue
    for pid, p in d.get('query', {}).get('pages', {}).items():
        if pid == '-1':
            print('MISS   %s' % t)
        else:
            print('OK     %-30s -> %-32s %7s bytes' % (t, p.get('title'), p.get('length')))
    time.sleep(1.1)
