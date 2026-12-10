# -*- coding: utf-8 -*-
"""Check 論衡 numbered subpages."""
import sys

from ws import get, session

sys.stdout.reconfigure(encoding='utf-8')
sess = session()
for t in ['論衡/13', '論衡/19', '論衡/23', '論衡/43']:
    d = get(sess, {'action': 'query', 'prop': 'revisions', 'titles': t,
                   'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
                   'format': 'json', 'formatversion': '2'})
    p = d['query']['pages'][0]
    c = p['revisions'][0]['slots']['main']['content']
    print('=' * 12, t, len(c))
    print(c[:300].replace('\n', ' | '))
    i = c.find('董')
    print('  董 @', i, repr(c[max(0, i - 100):i + 200]))
