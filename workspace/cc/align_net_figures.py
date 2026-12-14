# -*- coding: utf-8 -*-
"""L.571: align §一 'net CJK' figures with the CBETA net count; tidy notes."""
import glob
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

rows = {r['no']: r for r in json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))}
CN = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}


def cn2int(s):
    if s == '十':
        return 10
    if s.startswith('十'):
        return 10 + CN[s[1]]
    if '十' in s:
        a, b = s.split('十')
        return CN[a] * 10 + (CN[b] if b else 0)
    return CN[s]


changed = 0
for p in glob.glob('docs/经学文献/华严经细读/**/*.md', recursive=True):
    m = re.search(r'华严经细读_第(.+?)部_', p)
    if not m:
        continue
    no = cn2int(m.group(1))
    if no not in rows:
        continue
    t = io.open(p, encoding='utf-8').read()
    i, j = t.find('## 一、'), t.find('## 二、')
    if i < 0 or j < 0:
        continue
    seg = t[i:j]
    new = re.sub(r'品文净 \*\*[\d,]+ CJK\*\*',
                 '品文净 **%s CJK**' % format(rows[no]['cjk'], ','), seg, count=1)
    if new != seg:
        t = t[:i] + new + t[j:]
        io.open(p, 'w', encoding='utf-8', newline='\n').write(t)
        changed += 1
print('§一 net figures aligned:', changed)

BASE = 'docs/经学文献/华严经细读/第七会_普光明殿_等觉/'
fixes = [
    ('华严经细读_第二十九部_十忍品.md', '\n\n- 六十本对应', '\n- 六十本对应'),
    ('华严经细读_第三十部_阿僧祇品.md', '\n\n- 六十本对应', '\n- 六十本对应'),
    ('华严经细读_第三十一部_寿量品.md', '\n\n- 六十本对应', '\n- 六十本对应'),
    ('华严经细读_第三十二部_菩萨住处品.md', '\n\n- 六十本对应', '\n- 六十本对应'),
    ('华严经细读_第三十二部_菩萨住处品.md',
     '疏云「菩薩大悲，隨機住處能住非一，故名曰諸」',
     '疏云「曰菩薩大悲，隨機住處能住非一，故名曰諸」'),
]
for fname, a, b in fixes:
    p = BASE + fname
    t = io.open(p, encoding='utf-8').read()
    if a in t:
        io.open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(a, b, 1))
        print('tidied', fname, repr(a[:12]))
