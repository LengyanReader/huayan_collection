# -*- coding: utf-8 -*-
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
t = open('docs/宗派研究/老子：道、無為與一個被神化的作者.md', encoding='utf-8').read()
parts = re.split(r'(?m)^(## .*)$', t)
print('preamble', len(re.findall(r'[\u4e00-\u9fff]', parts[0])))
for i in range(1, len(parts), 2):
    title = parts[i]
    body = parts[i + 1] if i + 1 < len(parts) else ''
    n = len(re.findall(r'[\u4e00-\u9fff]', body))
    print(n, title)
print('TOTAL', len(re.findall(r'[\u4e00-\u9fff]', t)))
