# -*- coding: utf-8 -*-
"""Print context around a marker inside a source snapshot."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

key = sys.argv[1]
needle = sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 80
after = int(sys.argv[4]) if len(sys.argv) > 4 else 160

text = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
i = text.find(needle)
print('len', len(text), 'pos', i)
if i < 0:
    from difflib import SequenceMatcher
    sm = SequenceMatcher(None, text, needle, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    if blocks:
        b = max(blocks, key=lambda x: x.size)
        i = b.a
        print('closest block size', b.size, 'of', len(needle), 'at', i)
    else:
        sys.exit(0)
print('---')
print(text[max(0, i - before): i + after])
