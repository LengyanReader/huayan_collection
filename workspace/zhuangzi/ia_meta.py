# -*- coding: utf-8 -*-
"""Fetch Internet Archive metadata for candidate editions."""
import json
import sys
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
PROXY = 'http://127.0.0.1:7890'
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY}))

IDS = [
    '02092140.cn', '02092141.cn',
    '02092062.cn', '02092063.cn',
    '06048979.cn', '06048971.cn',
    '02092103.cn', '06048962.cn',
    'daoist-canon-daozang-zhengtong', 'daozang05_202201',
    'nlc-892-cbm0473-368668', 'nlc-892-cbm0359-368154',
]

for ident in IDS:
    try:
        with opener.open('https://archive.org/metadata/' + ident, timeout=40) as r:
            m = json.load(r)
    except Exception as e:
        print('##', ident, 'ERR', e)
        continue
    md = m.get('metadata', {})
    print('##', ident)
    for k in ('title', 'creator', 'date', 'publisher', 'description',
              'volume', 'language', 'identifier'):
        v = md.get(k)
        if isinstance(v, list):
            v = ' | '.join(map(str, v))
        if v:
            print('   %-12s %s' % (k, str(v)[:300]))
    files = [f['name'] for f in m.get('files', [])]
    for pat in ('.pdf', '_djvu.txt', '_djvu.xml', '_jp2.zip', '.epub'):
        hit = [f for f in files if pat in f]
        if hit:
            print('   files: %s%s' % (hit[:2], ' ...' if len(hit) > 2 else ''))
    print('   nfiles', len(files))
