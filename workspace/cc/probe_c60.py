# -*- coding: utf-8 -*-
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')
tot = 0
for p in range(1, 35):
    d = json.load(io.open('web/demo/data/sutra/c60/p%03d.json' % p, encoding='utf-8'))
    texts = [x for seg in d['segs'] for x in seg['paras']]
    n = sum(len(CJK.findall(x)) for x in texts)
    uniq = sum(len(CJK.findall(x)) for x in set(texts))
    tot += n
    print(p, d['title'], len(texts), n, uniq, 'DUPDIFF' if uniq != n else '')
print('total', tot)
