# -*- coding: utf-8 -*-
"""Inspect IA metadata for candidate Xunzi items."""
import json
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1'
S = requests.Session()
S.proxies.update(PROXY)
S.headers.update({'User-Agent': UA})

IDS = ['02091524.cn', '02091525.cn', '02091526.cn', '02091527.cn', '02091528.cn',
       '02091529.cn', '02091530.cn', '02091531.cn', '02091532.cn', '02091533.cn',
       '02091534.cn', '06072284.cn', '06082259.cn', '06082260.cn']
for i in IDS:
    try:
        r = S.get('https://archive.org/metadata/' + i, timeout=90)
        d = r.json()
        md = d.get('metadata', {})
        files = d.get('files', [])
        print('===', i)
        print('  title:', md.get('title'), '|', md.get('volume'))
        print('  desc :', str(md.get('description'))[:200])
        print('  date :', md.get('date'), '| collection:', md.get('collection'))
        print('  pages:', md.get('imagecount'), '| files:', len(files))
        for f in files:
            if f['name'].endswith('_djvu.txt'):
                print('  ocr  :', f['name'], f.get('size'))
    except Exception as e:
        print('ERR', i, repr(e)[:120])
    time.sleep(1.5)
