# -*- coding: utf-8 -*-
"""Probe titles for excavated Laozi witnesses."""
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
    '郭店楚簡', '郭店楚墓竹簡', '郭店楚簡老子', '老子 (郭店楚簡本)',
    '老子 (郭店楚簡)', '老子 (北京大學藏漢簡本)', '北京大學藏漢簡',
    '北京大學藏西漢竹書', '老子 (北大漢簡本)', '道德經 (敦煌寫本)',
    '道德經 (龍興觀碑本)', '道德經幢', '老子道德經幢',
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
            print('OK     %-34s -> %-30s %7s bytes' % (t, p.get('title'), p.get('length')))
    time.sleep(1.2)
