# -*- coding: utf-8 -*-
"""Preview a few Liezi-related pages."""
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


def show(title, mode='export', n=600):
    if mode == 'export':
        d = api({'action': 'query', 'prop': 'revisions', 'rvprop': 'content',
                 'rvslots': 'main', 'titles': title,
                 'format': 'json', 'formatversion': '2'})
        try:
            t = d['query']['pages'][0]['revisions'][0]['slots']['main']['content']
        except Exception:
            t = '<none>'
    else:
        d = api({'action': 'parse', 'page': title, 'prop': 'wikitext',
                 'format': 'json', 'formatversion': '2'})
        t = d['parse']['wikitext'] if d and 'parse' in d else '<none>'
        if isinstance(t, dict):
            t = t.get('*', '')
    print('=====', title, mode, len(t))
    print(t[:n].replace('\n', ' | ')[:n])
    time.sleep(3)


show('列子集釋/附1')
show('列子集釋/附2')
show('古今偽書考')
show('欽定四庫全書總目 (四庫全書本)/子部/卷146', 'parse')
show('列子 (四庫全書本)/卷1', 'parse', 400)
