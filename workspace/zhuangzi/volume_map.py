# -*- coding: utf-8 -*-
"""Derive 道藏本《南華真經註疏》 篇 -> 卷 mapping from the 35 卷 surrogates."""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')

rows = []
for n in range(1, 36):
    p = os.path.join(SRC, 'nanzhua_zhushu_%02d.txt' % n)
    if not os.path.exists(p):
        print('MISS vol', n)
        continue
    t = io.open(p, encoding='utf-8').read()
    head = t.strip().split('\n')[:8]
    title = [h for h in head if '卷之' in h]
    secs = re.findall(r'==\s*([^=\n]+?)\s*==', t)
    rows.append((n, title[0] if title else '', secs))

for n, title, secs in rows:
    print('卷%-2d %-18s %s' % (n, title.replace(' ', ''), ' | '.join(secs)))
