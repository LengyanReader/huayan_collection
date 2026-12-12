# -*- coding: utf-8 -*-
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

files = [f for f in os.listdir('docs/宗派研究')
         if f.endswith('.md') and any(k in f for k in
         ['周公', '孔子', '孟子', '老子', '莊子', '荀子', '列子', '董仲舒', '呂洞賓', '張三豐', '陳摶'])]

for f in files:
    t = open(os.path.join('docs/宗派研究', f), encoding='utf-8').read()
    quotes = re.findall(r'^> (.{15,})$', t, re.M)
    c = Counter(quotes)
    dups = [(q, n) for q, n in c.items() if n > 1 and not q.startswith('**')]
    print(f[:12], 'quotes', len(quotes), 'dups', len(dups))
    for q, n in dups[:5]:
        print('   x%d %s' % (n, q[:70]))
