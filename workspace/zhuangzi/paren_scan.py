# -*- coding: utf-8 -*-
import sys
import glob
import os
import re

sys.stdout.reconfigure(encoding='utf-8')
tot = 0
for p in sorted(glob.glob('sources/zz_*.txt')):
    t = open(p, encoding='utf-8').read()
    n = t.count('（')
    tot += n
    if n:
        ex = re.findall(r'.{6}（[^）]{1,8}）.{6}', t)[:2]
        print('%-22s %3d  %s' % (os.path.basename(p), n, ' | '.join(ex)))
print('total parentheses in 白文:', tot)
