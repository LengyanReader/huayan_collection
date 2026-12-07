# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
a = "('q063', 'mengzi_jinxin_shang', '君子有三樂', '得天下英才而教育之，三樂也'"
b = "('q063', 'mengzi_jinxin_shang', '孟子曰：「君子有三樂，而王天下不與存焉', '得天下英才而教育之，三樂也'"
if a in s:
    s = s.replace(a, b)
    print('ok')
else:
    print('MISS')
open(p, 'w', encoding='utf-8').write(s)
