# -*- coding: utf-8 -*-
"""List character mismatches between each chapter quotation and the Siku text."""
import collections
import importlib.util
import os
import re
import sys
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'mkquotes.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

pairs = collections.Counter()
bad = []
for qid, k, start, end, note in m.SPECS:
    if k not in m.CHAPTER:
        continue
    text = open(os.path.join(HERE, 'sources', k + '.txt'), encoding='utf-8').read()
    i, ie, f1 = m.locate(text, start)
    j, je, f2 = m.find_in(text, end, i)
    quote = re.sub(r'(?<!\n)\n(?!\n)', '', text[i:je]).strip()
    ck = m.CHAPTER[k]
    siku = m.key(m.norm(open(os.path.join(HERE, 'sources', ck + '.txt'), encoding='utf-8').read()))
    needle = m.key(m.norm(quote))
    if needle in siku:
        continue
    sm = SequenceMatcher(None, needle, siku, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    if not blocks:
        bad.append((qid, 'no block'))
        continue
    anchor = max(blocks, key=lambda b: b.size)
    off = anchor.b - anchor.a
    window = siku[max(0, off): off + len(needle)]
    diffs = [(a, b) for a, b in zip(needle, window) if a != b]
    if len(diffs) > 12 or len(window) < len(needle) * 0.9:
        bad.append((qid, 'messy %d diffs win %d/%d' % (len(diffs), len(window), len(needle))))
        continue
    for a, b in diffs:
        pairs[(a, b)] += 1

for (a, b), n in pairs.most_common():
    print('%s -> %s  %d' % (a, b, n))
print('--- messy:')
for x in bad:
    print(x)
