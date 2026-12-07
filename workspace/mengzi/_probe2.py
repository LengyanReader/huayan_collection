# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

t = open('workspace/mengzi/sources/mengzi_gaozi_xia.txt', encoding='utf-8').read()
for p in ['一', '去關', '市', '稅', '貉', '白圭']:
    i = t.find(p)
    print('\n--', p, i)
    if i >= 0:
        print(t[max(0, i - 150):i + 500].replace('\n', ' '))
