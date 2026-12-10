# -*- coding: utf-8 -*-
"""Search wikisource for 春秋決獄 primary traces."""
import sys

from ws import get, session

sys.stdout.reconfigure(encoding='utf-8')
sess = session()
for q in ['春秋決獄 董仲舒', '春秋決事比', '董仲舒 決獄', '通典 春秋決獄']:
    d = get(sess, {'action': 'query', 'list': 'search', 'srsearch': q,
                   'srlimit': '10', 'format': 'json', 'formatversion': '2'})
    print('=' * 8, q)
    for r in d['query']['search']:
        print('  ', r['title'])
