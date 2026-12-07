# -*- coding: utf-8 -*-
"""Locate 刺孟 and 孟子註疏 subpages."""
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


for j in ('09', '10', '11'):
    w = wikitext('論衡 (四庫全書本)/卷%s' % j)
    print('卷%s len=%d 刺孟=%s' % (j, len(w), '刺孟' in w))

print('==== 孟子註疏 index')
print(wikitext('孟子註疏')[:1200])
