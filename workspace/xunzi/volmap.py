# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
for n in range(1, 21):
    t = open(os.path.join('sources', 'jj_%02d.txt' % n), encoding='utf-8').read()
    lines = [x.strip() for x in t.split('\n') if x.strip()]
    head = [x for x in lines if x.startswith('卷') and '　' in x][:2]
    print(n, '|', ' / '.join(head)[:80])
