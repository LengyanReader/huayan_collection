# -*- coding: utf-8 -*-
"""Verify candidate pages mention Lü Dongbin; show context lines."""
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = {'User-Agent': 'huayan_collection-lv-research/0.1 (low-rate manual research)'}

TITLES = ['金蓮正宗仙源像傳', '夷堅志/志補12', '夷堅志/支景03', '夷堅志/丁卷18',
          '夷堅志/三志己01', '欽定四庫全書總目 (浙本)/卷147', '少室山房筆叢',
          '呂祖全書 (32卷本)/卷一', '呂祖全書 (32卷本)/序', '呂祖全書 (32卷本)/凡例',
          '呂祖寶誥', '呂祖志/卷四', '呂祖志/卷五', '呂祖志/卷六',
          '邯鄲記/01', '邯鄲記/03', '邯鄲道省悟黃粱夢', '呂洞賓三醉岳陽樓',
          '醒世恆言/第22卷', '飛劍記/01', '黃粱夢']

for t in TITLES:
    try:
        r = requests.get(API, params={'action': 'query', 'prop': 'extracts',
                                      'explaintext': 1, 'titles': t,
                                      'redirects': 1, 'format': 'json'},
                         proxies=PROXY, headers=UA, timeout=60)
        if r.status_code != 200:
            print('HTTP', r.status_code, t)
            time.sleep(4)
            continue
        pages = r.json().get('query', {}).get('pages', {})
        for pid, p in pages.items():
            if 'missing' in p:
                print('=== MISSING', t)
                continue
            ex = (p.get('extract') or '').strip()
            hits = [m.start() for m in re.finditer('呂', ex)]
            print('===', p.get('title'), 'len', len(ex), 'hits', len(hits))
            for h in hits[:4]:
                print('    ...', ex[max(0, h - 60):h + 80].replace('\n', ' '))
    except Exception as e:
        print('ERR', t, e)
    time.sleep(3)
