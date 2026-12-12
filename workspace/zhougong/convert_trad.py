# -*- coding: utf-8 -*-
import os
import re
import sys

from opencc import OpenCC

sys.stdout.reconfigure(encoding='utf-8')

src = 'docs/宗派研究/周公：历史人物、周初政治与礼乐典范的形成.md'
out = 'docs/宗派研究/周公：歷史人物、周初政治與禮樂典範的形成.md'
text = open(src, encoding='utf-8').read()
conv = OpenCC('s2t').convert(text)

# 修正常見的一對多誤轉（僅限本文語境）
fixes = [
    ('裏籍', '里籍'),
    ('餘一人', '余一人'),
    ('雲曰', '云曰'),
    ('麪', '麵'),
]
for a, b in fixes:
    if a in conv:
        print('fix', a, '->', b, conv.count(a))
        conv = conv.replace(a, b)

open(out, 'w', encoding='utf-8', newline='\n').write(conv)

# 差異摘要：列出所有被替換的片段
import difflib
sm = difflib.SequenceMatcher(None, text, conv, autojunk=False)
rows = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'replace':
        rows.append((text[i1:i2], conv[j1:j2]))
changed = len(rows)
print('replace blocks', changed)
pairs = {}
for a, b in rows:
    pairs[a] = pairs.get(a, 0) + 1
for a, b in sorted(pairs.items(), key=lambda x: -x[1])[:40]:
    print(repr(a), '->', repr(b), pairs[a])
