# -*- coding: utf-8 -*-
import re
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
q = '正統道藏 5305卷 512函 1476種'
r = requests.get('https://www.bing.com/search', params={'q': q}, proxies=P, headers={'User-Agent': UA}, timeout=60)
t = r.text
print(r.status_code, len(t))
for m in re.finditer(r'<h2[^>]*><a[^>]*href="([^"]+)"[^>]*>(.*?)</a></h2>', t, re.S):
    print(re.sub('<[^>]+>', '', m.group(2)), '|', m.group(1)[:160])
print('--- snippets')
for m in re.finditer(r'<p class="b_lineclamp[^"]*">(.*?)</p>', t, re.S):
    print(re.sub('<[^>]+>', '', m.group(1))[:220])
