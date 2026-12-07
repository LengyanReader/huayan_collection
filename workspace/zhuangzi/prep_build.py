# -*- coding: utf-8 -*-
"""Prepare HEAD standalone_articles.yaml + zhuangzi entry for a site build."""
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

ANCHOR = "  updated_at: '2026-12-05'\n- id: ruxue-overview"
ENTRY = """  updated_at: '2026-12-05'
- id: zhuangzi
  group: 道家与道教
  family: daojia
  order_in_group: 3
  title: 莊子：逍遙、齊物與一個被註疏了兩千年的人
  title_en: 'Zhuangzi: Free and Easy Wandering, Equalising Things, and a Man Commentated for Two Thousand Years'
  title_sub: 五層史料 · 其人其書 · 內七篇 · 道與天 · 死生語言 · 魏晉至明清詮釋
  doc: docs/宗派研究/莊子：逍遙、齊物與一個被註疏了兩千年的人.md
  back:
    tab: gap
    label: 文献页 · 道家与道教
  updated_at: '2026-12-06'
- id: ruxue-overview"""
assert text.count(ANCHOR) == 1, text.count(ANCHOR)
text = text.replace(ANCHOR, ENTRY, 1)
io.open(TARGET, 'w', encoding='utf-8', newline='\n').write(text)
io.open(HEAD, 'w', encoding='utf-8', newline='\n').write(text)
print('prepared', TARGET, len(text))
