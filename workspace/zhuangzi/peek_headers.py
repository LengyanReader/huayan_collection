# -*- coding: utf-8 -*-
import sys
import glob
import os
import re

sys.stdout.reconfigure(encoding='utf-8')
for p in sorted(glob.glob('sources/*.wiki.txt')):
    t = open(p, encoding='utf-8').read()
    m = re.search(r'\{\{Header[^{}]*\}\}', t)
    head = m.group(0)[:260] if m else '(no Header)'
    print('%-24s %s' % (os.path.basename(p).replace('.wiki.txt', ''), head.replace('\n', ' ')))
