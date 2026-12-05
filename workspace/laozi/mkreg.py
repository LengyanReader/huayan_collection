# -*- coding: utf-8 -*-
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
head = subprocess.run(['git', 'show', 'HEAD:data/translation/standalone_articles.yaml'],
                      capture_output=True).stdout.decode('utf-8')
anchor = """  back:
    tab: gap
    label: 文献页 · 道家与道教
  updated_at: '2026-11-30'
"""
entry = """  back:
    tab: gap
    label: 文献页 · 道家与道教
  updated_at: '2026-11-30'
- id: laozi
  group: 道家与道教
  family: daojia
  order_in_group: 2
  title: 老子：道、無為與一個被神化的作者
  title_en: 'Laozi: The Way, Non-Action, and a Deified Author'
  title_sub: 五層老子 · 其人其書 · 道與無為 · 治與柔弱 · 宗教化 · 唐宋封號
  doc: docs/宗派研究/老子：道、無為與一個被神化的作者.md
  back:
    tab: gap
    label: 文献页 · 道家与道教
  updated_at: '2026-12-05'
"""
assert head.count(anchor) == 1, head.count(anchor)
out = head.replace(anchor, entry)
open('workspace/laozi/standalone_head.yaml', 'w', encoding='utf-8', newline='\n').write(out)
print('ok', len(out))
