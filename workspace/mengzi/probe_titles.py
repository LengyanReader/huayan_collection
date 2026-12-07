# -*- coding: utf-8 -*-
"""Probe candidate Mengzi source titles on zh.wikisource (via local proxy)."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'

TITLES = [
    '孟子/梁惠王上', '孟子/梁惠王下', '孟子/公孫丑上', '孟子/公孫丑下',
    '孟子/滕文公上', '孟子/滕文公下', '孟子/離婁上', '孟子/離婁下',
    '孟子/萬章上', '孟子/萬章下', '孟子/告子上', '孟子/告子下',
    '孟子/盡心上', '孟子/盡心下',
    '史記 (維基文庫點校本)/卷074',
    '漢書/卷030',
    '隋書 (四庫全書本)/卷34',
    '舊唐書/卷24',
    '宋史/卷105',
    '原道',
    '孟子題辭',
    '孟子注疏/題辭解',
    '論衡/卷30',
    '孟子集注/序說',
]

s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})
for i in range(0, len(TITLES), 10):
    batch = TITLES[i:i + 10]
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'titles': '|'.join(batch),
        'prop': 'info', 'redirects': '1',
    }, timeout=60)
    print('status', r.status_code)
    try:
        data = r.json()
    except Exception:
        print(r.text[:200])
        continue
    pages = data.get('query', {}).get('pages', {})
    for pid, p in pages.items():
        print('%s %-28s %s' % (pid, p.get('title'), 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length')))
