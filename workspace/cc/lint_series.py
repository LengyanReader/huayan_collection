# -*- coding: utf-8 -*-
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

files = ['周公：历史人物、周初政治与礼乐典范的形成.md',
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

simp = '为说时东车马见观听语书读点还这个们来国图陈华岳云气万与从会无发学实义礼乐圣贤'
for f in files:
    t = open(os.path.join('docs/宗派研究', f), encoding='utf-8').read()
    ids = re.findall(r'id="([^"]+)"', t)
    dup = {k: v for k, v in collections.Counter(ids).items() if v > 1}
    heads = re.findall(r'^## (.+)$', t, re.M)
    print(f, 'CJK', len(re.findall(r'[\u4e00-\u9fff]', t)),
          'H2', len(heads), 'fig', t.count('<figure'),
          'EN', t.count('EN corresponding'),
          'dupIDs', list(dup)[:5],
          'simpl', {c: t.count(c) for c in simp if t.count(c)})
