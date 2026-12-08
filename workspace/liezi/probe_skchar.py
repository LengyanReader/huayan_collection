# -*- coding: utf-8 -*-
"""Resolve how many SKchar/□ gaps exist and what the rendered HTML shows."""
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})


def api(params, tries=6):
    for i in range(tries):
        try:
            r = sess.get(API, params=params, timeout=120)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(4 * (i + 1))
    return None


for n in range(1, 9):
    title = '列子 (四庫全書本)/卷%d' % n
    d = api({'action': 'parse', 'page': title, 'prop': 'wikitext|text',
             'format': 'json', 'formatversion': '2'})
    if not d:
        print('FAIL', n)
        continue
    wt = d['parse']['wikitext']
    if isinstance(wt, dict):
        wt = wt.get('*', '')
    html = d['parse']['text']
    if isinstance(html, dict):
        html = html.get('*', '')
    codes = re.findall(r'\{\{SKchar\|(\d+)\}\}', wt)
    boxes = wt.count('□')
    print('卷%d  SKchar=%d %s  □=%d' % (n, len(codes), sorted(set(codes)), boxes))
    # show rendered context around a SKchar position
    if codes:
        m = re.search(r'\{\{SKchar\|%s\}\}' % codes[0], wt)
        frag = wt[max(0, m.start() - 6):m.start() + 24]
        # find the same plain fragment in rendered text by stripping tags roughly
        text = re.sub(r'<[^>]+>', '', html)
        text = re.sub(r'\s+', '', text)
        plain = re.sub(r'\{\{SKchar\|\d+\}\}', '', frag)
        plain = re.sub(r'\{\{[^}]*\}\}', '', plain)
        plain = re.sub(r'\s+', '', plain)
        k = text.find(plain[:6]) if plain else -1
        print('   frag', repr(frag))
        print('   rendered around', repr(text[max(0, k):k + 24]) if k >= 0 else 'n/a')
    time.sleep(3)
