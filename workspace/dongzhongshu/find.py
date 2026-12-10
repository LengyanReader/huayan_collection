# -*- coding: utf-8 -*-
"""Print context of a needle in the點校本 (or any source)."""
import glob
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
needle = sys.argv[1]
files = sys.argv[2:] or sorted(glob.glob('sources/fD_*.txt'))
for f in files:
    if '.wiki.' in f:
        continue
    t = open(f, encoding='utf-8').read()
    for m in re.finditer(re.escape(needle), t):
        i = m.start()
        print('--- %s @%d' % (f, i))
        print(t[max(0, i - 260):i + 320].replace('\n', ' | '))
