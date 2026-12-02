# -*- coding: utf-8 -*-
import re
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
q = '正統道藏 5305卷 512函'
for base in ['https://html.duckduckgo.com/html/', 'https://www.baidu.com/s']:
    try:
        if 'duck' in base:
            r = requests.post(base, data={'q': q}, proxies=P, headers={'User-Agent': UA}, timeout=60)
        else:
            r = requests.get(base, params={'wd': q}, proxies=P, headers={'User-Agent': UA}, timeout=60)
        print('==', base, r.status_code, len(r.text))
        t = r.text
        for m in re.finditer(r'class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', t, re.S):
            print(re.sub('<[^>]+>', '', m.group(2))[:100], '|', m.group(1)[:140])
        for m in re.finditer(r'<h3[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', t, re.S):
            print(re.sub('<[^>]+>', '', m.group(2))[:100], '|', m.group(1)[:140])
    except Exception as exc:
        print('ERR', base, exc)
