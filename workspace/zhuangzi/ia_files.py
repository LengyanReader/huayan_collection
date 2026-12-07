# -*- coding: utf-8 -*-
"""List file sizes for candidate IA editions."""
import json
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
PROXY = 'http://127.0.0.1:7890'
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY}))

IDS = ['02092140.cn', '02092062.cn', '06048962.cn', 'daoist-canon-daozang-zhengtong']

for ident in IDS:
    with opener.open('https://archive.org/metadata/' + ident, timeout=60) as r:
        m = json.load(r)
    print('##', ident, m['metadata'].get('title'))
    for f in m['files']:
        if f['name'].endswith(('_djvu.txt', '_djvu.xml', '.pdf')):
            print('   %-70s %10d' % (f['name'], int(f.get('size', 0))))
