# -*- coding: utf-8 -*-
"""Third probe: look inside candidate pages; search for missing classics."""
import sys
import time
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research)'
sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def get(params, tries=3):
    for a in range(tries):
        try:
            r = sess.get('https://zh.wikisource.org/w/api.php', params=params, timeout=40)
            if r.status_code == 200:
                return r.json()
        except Exception as e:
            print('ERR', e)
        time.sleep(4 + a * 4)
    return None


PEEK = ['道德經', '太上玄元道徳經', '老子 (帛書校勘版)', '論衡 (四庫全書本)/卷24',
        '道德經古本篇', '老子銘', '猶龍傳']
for t in PEEK:
    d = get({'action': 'query', 'format': 'json', 'titles': t, 'prop': 'extracts',
             'explaintext': '1', 'exchars': '260'})
    if not d:
        print('FAIL', t)
        continue
    for pid, p in d.get('query', {}).get('pages', {}).items():
        txt = (p.get('extract') or '').replace('\n', ' / ')
        print('=== %s (%s)\n%s\n' % (p.get('title'), p.get('length'), txt[:260]))
    time.sleep(1.2)

for kw in ['列仙傳 老子', '神仙傳 老子', '朱子語類 老子', '王弼 老子注']:
    d = get({'action': 'query', 'format': 'json', 'list': 'search',
             'srsearch': kw, 'srlimit': 6})
    print('--- search:', kw)
    for h in (d or {}).get('query', {}).get('search', []):
        print('  %8d  %s' % (h['size'], h['title']))
    time.sleep(1.2)
