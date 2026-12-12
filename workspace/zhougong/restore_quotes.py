# -*- coding: utf-8 -*-
"""Restore original (traditional) quotation strings inside a converted doc."""
import sys

import yaml
from opencc import OpenCC

sys.stdout.reconfigure(encoding='utf-8')

DOC = 'docs/宗派研究/周公：歷史人物、周初政治與禮樂典範的形成.md'
cc = OpenCC('s2t')
reg = yaml.safe_load(open('workspace/zhougong/quotes.yaml', encoding='utf-8'))
quotes = sorted((q['text'] for q in reg['quotes']), key=len, reverse=True)

t = open(DOC, encoding='utf-8').read()
restored = 0
for q in quotes:
    c = cc.convert(q)
    if q in t:
        continue
    if c in t:
        t = t.replace(c, q, 1)
        restored += 1
    else:
        print('MISSING', q[:40])
open(DOC, 'w', encoding='utf-8', newline='\n').write(t)
print('restored', restored, 'of', len(quotes))
