# -*- coding: utf-8 -*-
"""Grep helper across fetched sources."""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

terms = sys.argv[1:] or ['洞賓']
for path in sorted(glob.glob(os.path.join(SRC, '*.txt'))):
    if path.endswith('.wiki.txt'):
        continue
    t = open(path, encoding='utf-8').read()
    name = os.path.basename(path)
    hits = []
    for term in terms:
        for m in re.finditer(re.escape(term), t):
            hits.append((m.start(), term))
    if not hits:
        continue
    hits.sort()
    print('====', name, len(hits))
    last = -999
    shown = 0
    for pos, term in hits:
        if pos - last < 60:
            continue
        last = pos
        print('  [%s] %s' % (term, t[max(0, pos - 50):pos + 70].replace('\n', ' ')))
        shown += 1
        if shown >= 8:
            break
