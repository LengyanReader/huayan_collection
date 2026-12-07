# -*- coding: utf-8 -*-
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
path = sys.argv[1]
t = open(path, encoding='utf-8').read()
paras = t.split('\n\n')
for p in paras:
    n = len(re.findall(r'[\u4e00-\u9fff]', p))
    if n > 40:
        head = p.replace('\n', ' ')[:34]
        print('%4d | %s' % (n, head))
