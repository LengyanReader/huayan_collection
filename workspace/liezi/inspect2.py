# -*- coding: utf-8 -*-
"""Locate the Liezi entry in Siku Zongmu and check Songshi year."""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')

t = open(os.path.join(SRC, 'siku_146.txt'), encoding='utf-8').read()
i = t.find('列子')
print('siku first 列子 @', i)
print(t[max(0, i - 200):i + 1200])

s = open(os.path.join(SRC, 'songshi_007.txt'), encoding='utf-8').read()
j = s.find('加號列子')
print('\n--- songshi context ---')
print(s[max(0, j - 700):j + 80])
for m in re.finditer(r'景德[元二三四五]年', s):
    print('year@', m.start(), s[m.start():m.start() + 30].replace('\n', ' '))
