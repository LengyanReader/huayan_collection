# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FILES = ['周公：歷史人物、周初政治與禮樂典範的形成.md',
         '孔子：史料、觀念與後世形象.md',
         '孟子：性善、仁政與士的尊嚴.md',
         '老子：道、無為與一個被神化的作者.md',
         '莊子：逍遙、齊物與一個被註疏了兩千年的人.md',
         '荀子：性惡、禮義與一個被重估兩千年的人.md',
         '列子：貴虛、寓言與一個被疑了千年的書.md',
         '董仲舒：天人、災異與一個為漢制法的儒生.md',
         '呂洞賓：內丹、劍仙與一個被追封千年的道士.md',
         '張三豐：邋遢、隱仙與一個被四次追認的道士.md',
         '陳摶：睡仙、圖書易學與一個被層層追認的隱士.md']

# Chinese numerals for reign years already textual; we look for digit years in parens
pat = re.compile(r'[（(]\s*(\d{3,4})\s*[）)]')
for f in FILES:
    t = open(os.path.join('docs/宗派研究', f), encoding='utf-8').read()
    rows = []
    for m in pat.finditer(t):
        y = int(m.group(1))
        if 500 <= y <= 2000:
            start = max(0, m.start()-40)
            end = m.end()+40
            rows.append(t[start:end].replace('\n', ' '))
    print('=' * 25, f[:16], len(rows))
    for r in rows:
        print('  ', r)
