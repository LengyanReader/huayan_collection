# -*- coding: utf-8 -*-
"""Prepare HEAD standalone_articles.yaml + xunzi entry for a site build."""
import io
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HEAD = os.path.join(ROOT, '.git', 'head_articles.tmp.yaml')
TARGET = os.path.join(ROOT, 'data', 'translation', 'standalone_articles.yaml')

os.system('git -C "%s" show HEAD:data/translation/standalone_articles.yaml > "%s"'
           % (ROOT, HEAD))
text = io.open(HEAD, encoding='utf-8').read()

ANCHOR = "  updated_at: '2026-12-04'\n- id: daojia-origins"
ENTRY = """  updated_at: '2026-12-04'
- id: xunzi
  group: 儒学与经学
  family: ruxue
  order_in_group: 5
  title: 荀子：性惡、禮義與一個被重估兩千年的人
  title_en: 'Xunzi: Bad Nature, Ritual Rightness, and a Man Revalued for Two Thousand Years'
  title_sub: 四層史料 · 其人其書 · 性偽禮義 · 天論解蔽 · 正名性惡 · 王制議兵 · 荀學升降
  doc: docs/宗派研究/荀子：性惡、禮義與一個被重估兩千年的人.md
  back:
    tab: gap
    label: 文献页 · 儒学与经学
  updated_at: '2026-12-07'
- id: daojia-origins"""
assert text.count(ANCHOR) == 1, text.count(ANCHOR)
text = text.replace(ANCHOR, ENTRY, 1)
io.open(TARGET, 'w', encoding='utf-8', newline='\n').write(text)
io.open(HEAD, 'w', encoding='utf-8', newline='\n').write(text)
print('prepared', TARGET, len(text))
