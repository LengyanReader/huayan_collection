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

SUSPECT = '为说时东车马见观听语书读点还这个们来国图华气万与从会发学实义礼乐圣贤无云岳从'

for f in FILES:
    t = open(os.path.join('docs/宗派研究', f), encoding='utf-8').read()
    hits = {}
    for ch in SUSPECT:
        for m in re.finditer(ch, t):
            # skip if inside a blockquote line that is a citation (starts with '>')
            line_start = t.rfind('\n', 0, m.start()) + 1
            line = t[line_start:t.find('\n', m.start())]
            if line.lstrip().startswith('>'):
                continue
            hits.setdefault(ch, []).append(t[max(0, m.start()-12):m.start()+13].replace('\n', ' '))
    print('=====', f[:14])
    for ch, ctx in hits.items():
        print('  ', ch, len(ctx), '|', ctx[0])
