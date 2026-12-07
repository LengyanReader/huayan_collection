# -*- coding: utf-8 -*-
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
t = open('docs/宗派研究/老子：道、無為與一個被神化的作者.md', encoding='utf-8').read()
print('CJK', len(re.findall(r'[\u4e00-\u9fff]', t)))
print('figures', t.count('<figure'))
print('figcaptions', len(re.findall(r'圖[一二三四五六七八九十]', t)))
print('EN blocks', t.count('**EN corresponding'))
print('tables', len(re.findall(r'(?m)^\|[-: |]+\|$', t)))
print('h2', len(re.findall(r'(?m)^## ', t)))
print('blockquotes', len(re.findall(r'(?m)^> ', t)))
print('placeholders', t.count('@@q'))
