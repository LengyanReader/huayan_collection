# -*- coding: utf-8 -*-
import glob
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
total = 0
for p in sorted(glob.glob('workspace/laozi/parts/*.md')):
    s = open(p, encoding='utf-8').read()
    n = len(re.findall(r'[\u4e00-\u9fff]', s))
    total += n
    print(p, n, len(s))
print('TOTAL', total)
