# -*- coding: utf-8 -*-
"""Find 論衡 本性/變動/感虛 pages."""
import sys

from ws import get, pages, session

sys.stdout.reconfigure(encoding='utf-8')
sess = session()
for q in ['論衡 本性', '論衡 變動', '論衡 感虛']:
    d = get(sess, {'action': 'query', 'list': 'search', 'srsearch': q,
                   'srlimit': '8', 'format': 'json', 'formatversion': '2'})
    print('=' * 8, q)
    for r in d['query']['search']:
        print('  ', r['title'])
