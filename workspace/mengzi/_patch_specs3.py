# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ("'故說《詩》者', '是為得之'", "'故說詩者', '是為得之'"),
    ("'什一，去關市之征', '以待來年然後已'",
     "'白圭曰：「吾欲二十而取一', '大貉、小貉也'"),
    ("'後車數十乘', '不亦泰乎'", "'後車數十乘', '不以泰乎'"),
]
for a, b in pairs:
    if a not in s:
        print('MISS', a[:40])
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
