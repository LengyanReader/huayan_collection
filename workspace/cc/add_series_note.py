# -*- coding: utf-8 -*-
"""Insert a 'series coordinate' note at the end of section 7 in each pindu article."""
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

ROOT = 'docs/经学文献/华严经细读'
rows = {r['no']: r for r in json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))}
order = sorted(rows.values(), key=lambda r: -r['cjk'])
rank = {r['no']: k + 1 for k, r in enumerate(order)}
total = sum(r['cjk'] for r in rows.values())

files = []
for root, dirs, fs in os.walk(ROOT):
    for f in fs:
        m = re.match(r'华严经细读_第(.+?)部_', f)
        if f.endswith('.md') and m:
            cn = m.group(1)
            # convert Chinese numeral
            files.append((os.path.join(root, f), f))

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

done = 0
for path, f in files:
    m = re.match(r'华严经细读_第(.+?)部_', f)
    no = cn2int(m.group(1))
    if no not in rows:
        print('SKIP no', no, f)
        continue
    t = io.open(path, encoding='utf-8').read()
    if '系列坐标（L.570）' in t:
        continue
    i = t.find('## 八、')
    if i == -1:
        print('NO SEC8', f)
        continue
    # existing CJK in section 7
    s7 = t[t.find('## 七、'):i]
    mm = re.search(r'\|\s*CJK（净）\s*\|\s*\**([\d,]+)', s7)
    old = int(mm.group(1).replace(',', '')) if mm else None
    r = rows[no]
    note = ('> **系列坐标（L.570）**：本品按 CBETA 品界净口径复算为 **%s CJK**，居三十九品第 **%d** 位（1＝最长），占全经 %.3f%%。'
            % (format(r['cjk'], ','), rank[no], 100.0 * r['cjk'] / total))
    if old is not None and old != r['cjk']:
        note += '本篇前文所记 %s 系旧口径（含品题或标点折算），两存不裁。' % format(old, ',')
    note += '同尺复算见 `华严经细读_三十九品实测总表.md`。\n\n'
    t = t[:i] + note + t[i:]
    io.open(path, 'w', encoding='utf-8', newline='\n').write(t)
    done += 1

print('inserted', done)
