# -*- coding: utf-8 -*-
"""Parse the Wikisource 正統道藏 catalogue into per-section counts."""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
t = open('workspace/daojia/sources/正統道藏.txt', encoding='utf-8').read()

sections = []
cur_top = None
cur_sub = None
counts = {}
order = []
for line in t.splitlines():
    s = line.strip()
    m = re.match(r'^==([^=].*?)==$', s)
    if m:
        cur_top = m.group(1).strip()
        cur_sub = None
        continue
    m = re.match(r'^===([^=].*?)===$', s)
    if m:
        cur_sub = m.group(1).strip()
        continue
    if s.startswith('《'):
        key = (cur_top, cur_sub)
        if key not in counts:
            counts[key] = 0
            order.append(key)
        counts[key] += 1

total = 0
for k in order:
    print(k[0], '|', k[1], '|', counts[k])
    total += counts[k]
print('TOTAL', total)

# 部 level
bu = {}
for (top, sub), n in counts.items():
    bu[top] = bu.get(top, 0) + n
print('--- by 部')
for k, v in bu.items():
    print(k, v)

# juan totals: parse 卷 numbers in titles
juan = 0
per_bu_juan = {}
cur_top = None
for line in t.splitlines():
    s = line.strip()
    m = re.match(r'^==([^=].*?)==$', s)
    if m:
        cur_top = m.group(1).strip()
        continue
    if s.startswith('《'):
        mj = re.search(r'([一二三四五六七八九十百千零〇两]+)卷', s)
        if mj:
            cn = mj.group(1)
            mp = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}
            if cn in mp:
                v = mp[cn]
            else:
                # crude: handle 十X, X十, X十Y, 百
                v = 0
                if '百' in cn:
                    v += 100 * (mp.get(cn.split('百')[0], 1) if cn.split('百')[0] else 1)
                    cn = cn.split('百', 1)[1]
                if '十' in cn:
                    a, b = cn.split('十')
                    v += (mp.get(a, 1) if a else 1) * 10 + (mp.get(b, 0) if b else 0)
                elif cn:
                    v += mp.get(cn, 0)
            juan += v
            per_bu_juan[cur_top] = per_bu_juan.get(cur_top, 0) + v
print('--- juan total (parsed)', juan)
for k, v in per_bu_juan.items():
    print(k, v)

json.dump({'sections': [{'bu': k[0], 'lei': k[1], 'n': counts[k]} for k in order],
           'by_bu': bu, 'by_bu_juan': per_bu_juan, 'total_entries': total, 'total_juan_parsed': juan},
          open('workspace/daojia/daozang_catalog_counts.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
