# -*- coding: utf-8 -*-
"""Inspect 四書章句集註 index and probe 論衡 subpages."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-mengzi-research/0.1 (low-rate manual research; contact: repo owner)'
s = requests.Session()
s.proxies.update(PROXY)
s.headers.update({'User-Agent': UA})


def wikitext(title):
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'parse', 'format': 'json', 'page': title, 'prop': 'wikitext'}, timeout=60)
    d = r.json()
    return d['parse']['wikitext']['*'] if 'parse' in d else 'ERR'


print('==== 四書章句集註 (tail)')
w = wikitext('四書章句集註')
print(w[-1800:])

print('==== 論衡/30')
print(wikitext('論衡/30')[:400])

for t in ['論衡/29', '論衡/31', '四書章句集註/孟子序說', '四書章句集註/孟子一卷']:
    r = s.get('https://zh.wikisource.org/w/api.php', params={
        'action': 'query', 'format': 'json', 'titles': t, 'prop': 'info'}, timeout=60)
    p = list(r.json()['query']['pages'].values())[0]
    print(t, 'MISSING' if 'missing' in p else 'ok len=%s' % p.get('length'))
