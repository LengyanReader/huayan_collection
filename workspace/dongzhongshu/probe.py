# -*- coding: utf-8 -*-
"""Print context of needles across chosen sources (glob-safe)."""
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

pats = sys.argv[1:]
if not pats:
    print('usage: probe.py NEEDLE [NEEDLE...]')
    sys.exit(1)

for needle in pats:
    print('=' * 16, needle)
    for f in sorted(glob.glob(os.path.join(SRC, '*.txt'))):
        if '.wiki.' in f:
            continue
        text = open(f, encoding='utf-8').read()
        hits = list(re.finditer(re.escape(needle), text))
        if not hits:
            continue
        print('--', os.path.basename(f), 'x%d' % len(hits))
        for m in hits[:2]:
            i = m.start()
            print('   ', text[max(0, i - 90):i + 150].replace('\n', ' | '))
