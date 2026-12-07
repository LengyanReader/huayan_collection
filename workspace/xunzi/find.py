# -*- coding: utf-8 -*-
"""Show context around a needle in a source snapshot."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')
key, needle = sys.argv[1], sys.argv[2]
span = int(sys.argv[3]) if len(sys.argv) > 3 else 160
t = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
i = t.find(needle)
if i < 0:
    print('NOT FOUND', key, needle)
    sys.exit(1)
print(t[max(0, i - 40):i + span])
