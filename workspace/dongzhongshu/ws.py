# -*- coding: utf-8 -*-
"""Small wikisource API helper with proxy and retries."""
import time

import requests

API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-dongzhongshu-research/0.1 (low-rate manual research)'
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}


def session():
    s = requests.Session()
    s.proxies.update(PROXY)
    s.headers.update({'User-Agent': UA})
    return s


def get(sess, params, tries=8):
    last = None
    for attempt in range(tries):
        try:
            r = sess.get(API, params=params, timeout=240)
            if r.status_code == 200:
                return r.json()
            last = 'status %s' % r.status_code
        except Exception as e:
            last = type(e).__name__
        time.sleep(min(8 * (attempt + 1), 40))
    print('   give up:', last)
    return None


def pages(sess, titles, prop='info', **kw):
    d = get(sess, dict({'action': 'query', 'titles': '|'.join(titles),
                        'prop': prop, 'format': 'json', 'formatversion': '2',
                        'redirects': '1'}, **kw))
    if not d:
        return []
    return d['query']['pages']
