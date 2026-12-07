# -*- coding: utf-8 -*-
import io
import sys

sys.stdout.reconfigure(encoding='utf-8')
t = io.open(r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\witness.py',
            encoding='utf-8').read()
i = t.find("'nanzhua_zhushu_01'")
print(t[i - 20:i + 900])
print('~~~~')
j = t.find('def main')
print(t[j:j + 2800])
