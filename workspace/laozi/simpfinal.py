# -*- coding: utf-8 -*-
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
BAD = '动体计补这让吴说时国东车门问题实际发现认识应该经济产业务农动员机关单位领导团队员价钱专利为对开关节约变换级别绝对经'
t = open('docs/宗派研究/老子：道、無為與一個被神化的作者.md', encoding='utf-8').read()
lines = t.split('\n')
for i, line in enumerate(lines, 1):
    hits = [ch for ch in line if ch in BAD]
    if hits:
        print('%d %s | %s' % (i, ''.join(sorted(set(hits))), line[:80]))
