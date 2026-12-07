# -*- coding: utf-8 -*-
"""Probe round four: institutions, criticism, and commentary layers."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})

TITLES = [
    '明史/卷50', '明史/卷050', '明史/卷139',
    '荀子/非十二子', '荀子/非十二子篇', '韓非子/顯學',
    '尊孟辨', '尊孟辨 (四庫全書本)/原序', '尊孟辨 (四庫全書本)/卷上',
    '孟子註疏', '孟子註疏/孟子注疏題辭解',
    '四書章句集註/孟子序說', '四書章句集註/讀論語孟子法',
    '鄒縣重修亞聖孟子廟碑', '孟子字義疏證',
    '漢書/卷036', '漢書/卷062', '隋書 (四庫全書本)/卷34',
]
for i in range(0, len(TITLES), 10):
    batch = TITLES[i:i + 10]
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'titles': '|'.join(batch),
        'prop': 'info', 'redirects': '1',
    }, timeout=60)
    pages = r.json().get('query', {}).get('pages', {})
    for pid, p in pages.items():
        print('%-42s %s' % (p.get('title'), 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length')))

print('==== 論衡 (四庫全書本) index tail')
r = s.get('https://zh.wikisource.org/w/api.php', params={
    'action': 'parse', 'format': 'json', 'page': '論衡 (四庫全書本)', 'prop': 'wikitext'}, timeout=60)
w = r.json()['parse']['wikitext']['*']
print(w[-1200:])
