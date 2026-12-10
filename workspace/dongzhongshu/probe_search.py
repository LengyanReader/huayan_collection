# -*- coding: utf-8 -*-
"""Search wikisource for 四庫總目 春秋繁露 提要 and other missing pages."""
import sys

from ws import get, session

sys.stdout.reconfigure(encoding='utf-8')
sess = session()

for q in ['春秋繁露 四庫全書總目', '春秋繁露 提要', '董仲舒 春秋繁露']:
    d = get(sess, {'action': 'query', 'list': 'search', 'srsearch': q,
                   'srlimit': '15', 'format': 'json', 'formatversion': '2'})
    print('=' * 10, q)
    for r in d['query']['search']:
        print('  ', r['title'])
