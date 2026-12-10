# -*- coding: utf-8 -*-
"""Probe 決獄-related pages."""
import sys

from ws import get, session

sys.stdout.reconfigure(encoding='utf-8')
sess = session()
for t in ['太平御覽 (四庫全書本)/卷0640', '通典/卷166', '經義考 (四庫全書本)/卷171',
          '野客叢書/卷01', '玉海 (四庫全書本)/卷040']:
    d = get(sess, {'action': 'parse', 'page': t, 'prop': 'text', 'format': 'json',
                   'formatversion': '2', 'disableeditsection': '1'})
    try:
        h = d['parse']['text']
        print('=' * 12, t, len(h))
        for kw in ['董仲舒', '春秋決']:
            i = h.find(kw)
            print('  ', kw, '@', i)
            if i > 0:
                print('  ', h[max(0, i - 200):i + 700])
    except Exception as e:
        print(t, 'ERR', e)
