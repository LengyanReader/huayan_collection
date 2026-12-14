# -*- coding: utf-8 -*-
"""Fix rank direction (1 = longest) in the 39 article notes."""
import glob
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

rows = {r['no']: r for r in json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))}
order = sorted(rows.values(), key=lambda r: -r['cjk'])
rank = {r['no']: k + 1 for k, r in enumerate(order)}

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

fixed = 0
for p in glob.glob('docs/经学文献/华严经细读/**/*.md', recursive=True):
    m = re.search(r'华严经细读_第(.+?)部_', p)
    if not m or '系列坐标（L.570）' not in io.open(p, encoding='utf-8').read():
        continue
    no = cn2int(m.group(1))
    t = io.open(p, encoding='utf-8').read()
    new = re.sub(r'(居三十九品第 \*\*)\d+(\*\* 位)', r'\g<1>%d\g<2>' % rank[no], t)
    if new != t:
        io.open(p, 'w', encoding='utf-8', newline='\n').write(new)
        fixed += 1
print('fixed notes', fixed)
print('rank check: 31 ->', rank[31], '39 ->', rank[39], '1 ->', rank[1])
