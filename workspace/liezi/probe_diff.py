# -*- coding: utf-8 -*-
"""Diagnose why a chapter quotation does not match the Siku text."""
import importlib.util
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'mkquotes.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

qid = sys.argv[1]
target = next(s for s in m.SPECS if s[0] == qid)
text = open(os.path.join(HERE, 'sources', target[1] + '.txt'), encoding='utf-8').read()
i, ie, f1 = m.locate(text, target[2])
j, je, f2 = m.find_in(text, target[3], i)
import re
quote = re.sub(r'(?<!\n)\n(?!\n)', '', text[i:je]).strip()
ck = m.CHAPTER[target[1]]
siku = m.key(m.norm(open(os.path.join(HERE, 'sources', ck + '.txt'), encoding='utf-8').read()))
needle = m.key(m.norm(quote))
print('quote key len', len(needle))
# longest common prefix against best offset
from difflib import SequenceMatcher
best = (0, -1)
for k in range(0, len(siku) - 10, 1):
    pass
sm = SequenceMatcher(None, needle, siku, autojunk=False)
blocks = sm.get_matching_blocks()
print('longest block', max(b.size for b in blocks))
b = max(blocks, key=lambda x: x.size)
print('quote around block:', needle[max(0, b.a - 30): b.a + b.size + 30])
print('siku around block :', siku[max(0, b.b - 30): b.b + b.size + 30])
