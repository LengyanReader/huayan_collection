# -*- coding: utf-8 -*-
"""Fourth probe: verify remaining titles."""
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
    '老子 (匯校版)', '老子 (郭店楚簡本)', '道德真經', '河上公章句', '老子指歸',
    '老子注 (四庫全書本)', '神仙傳/卷一', '朱子語類/125', '列仙傳 (四庫全書本)/卷上',
    '太上混元老子史略', '道德經 (敦煌寫本)', '老子 (帛書本)', '道德經注釋 (黃元吉)',
    '論衡 (四庫全書本)/卷7', '論衡/卷7', '原道', '韓非子/六反', '史記 (維基文庫點校本)/卷049',
]

for t in TITLES:
    for a in range(3):
        try:
            r = sess.get('https://zh.wikisource.org/w/api.php',
                         params={'action': 'query', 'format': 'json', 'titles': t,
                                 'redirects': '1', 'prop': 'info'}, timeout=40)
            if r.status_code != 200:
                time.sleep(4 + a * 4)
                continue
            d = r.json()
            break
        except Exception:
            time.sleep(4 + a * 4)
    else:
        print('FAIL', t)
        continue
    for pid, p in d.get('query', {}).get('pages', {}).items():
        if pid == '-1':
            print('MISS   %s' % t)
        else:
            print('OK     %-36s -> %-34s %7s bytes' % (t, p.get('title'), p.get('length')))
    time.sleep(1.1)
