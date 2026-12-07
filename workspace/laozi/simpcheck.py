# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
BAD = '动体计补这让吴说时国东车门问题实际发现认识应该经济产业务农动员机关单位领导团队员价钱专利为对开关节约变换级别绝对'
for p in ['p01', 'p02', 'p03', 'p04', 'p05', 'p06', 'p07', 'p08', 'p09', 'p10']:
    path = 'workspace/laozi/parts/%s.md' % p
    for i, line in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        hits = [ch for ch in line if ch in BAD]
        if hits:
            print('%s:%d %s | %s' % (p, i, ''.join(hits), line[:90]))
