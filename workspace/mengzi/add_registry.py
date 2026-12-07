# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'data/translation/standalone_articles.yaml'
s = open(p, encoding='utf-8').read()
block = """- id: mengzi
  group: 儒学与经学
  family: ruxue
  order_in_group: 4
  title: 孟子：性善、仁政與士的尊嚴
  title_en: 'Mencius: Human Nature, Humane Government, and the Dignity of the Scholar'
  title_sub: 四層史料 · 性善四端 · 仁政藍圖 · 義利君臣 · 修養知言 · 亞聖升格
  doc: docs/宗派研究/孟子：性善、仁政與士的尊嚴.md
  back:
    tab: gap
    label: 文献页 · 儒学与经学
  updated_at: '2026-12-04'
"""
anchor = '- id: daojia-origins\n'
assert anchor in s and 'id: mengzi' not in s
s = s.replace(anchor, block + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
