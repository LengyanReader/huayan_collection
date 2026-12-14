# -*- coding: utf-8 -*-
"""Compute series-wide metrics and emit (a) a report table, (b) per-article snippets."""
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

rows = json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))
TOTAL = sum(r['cjk'] for r in rows)

# 会 assignment (品次 ranges per 总纲 §七)
HUI = [
    ('第一会 菩提场', 1, 6),
    ('第二会 普光明殿', 7, 12),
    ('第三会 忉利天宫', 13, 18),
    ('第四会 夜摩天宫', 19, 22),
    ('第五会 兜率天宫', 23, 25),
    ('第六会 他化自在天', 26, 26),
    ('第七会 普光明殿重会', 27, 37),
    ('第八会 普光明殿', 38, 38),
    ('第九会 逝多林', 39, 39),
]


def hui_of(no):
    for name, a, b in HUI:
        if a <= no <= b:
            return name
    return '?'


order = sorted(range(len(rows)), key=lambda i: -rows[i]['cjk'])
rank = {rows[i]['no']: k + 1 for k, i in enumerate(order)}

print('no\thui\tjuan\tcjk\tp\tlg\tl\tshare\trand\tneighbor')
for i, r in enumerate(rows):
    prev_c = rows[i - 1]['cjk'] if i else 0
    next_c = rows[i + 1]['cjk'] if i + 1 < len(rows) else 0
    print('%d\t%s\t%d-%d\t%d\t%d\t%d\t%d\t%.3f%%\t%d/%d\t%d/%d' % (
        r['no'], hui_of(r['no']), r['juan_start'], r['juan_end'], r['cjk'],
        r['p'], r['lg'], r['l'], 100.0 * r['cjk'] / TOTAL, rank[r['no']], len(rows),
        prev_c, next_c))

print('\nmedian CJK', sorted(r['cjk'] for r in rows)[len(rows) // 2])
print('mean CJK', round(TOTAL / len(rows)))
print('max', max(rows, key=lambda r: -r['cjk'])['title'], max(r['cjk'] for r in rows))
print('min', min(rows, key=lambda r: -r['cjk'])['title'], min(r['cjk'] for r in rows))

# per-article snippet
SNIP = '''### 7.9 全系列实测坐标（L.569·程序复算）

| 项 | 值 |
|---|---|
| 品次／会次 | 第 {no} 品（共 39）·{hui} |
| 卷次 | 卷第 {j1}{jdash}{j2} |
| 品文 CJK（净·不含品题） | **{cjk:,}** |
| 长行段 `<p>` | {p} |
| 偈颂 `<lg>`／`<l>` | {lg}／{l} |
| 占全经品文比 | {share:.3f}%（全经 {total:,} CJK） |
| 篇幅位次 | 第 {rank} 位（39 品中，1＝最长） |
| 邻品篇幅 | 前品 {prevc:,}／后品 {nextc:,} |

> **复算**：`python workspace/cc/extract_pin_stats.py`（源 `data/references/cbeta/T10n0279.xml`；按 `<cb:div type="pin">` 切分，净 CJK 不含品题目录行）。本表与前文旧记数字若有一二之差，系口径不同（旧记多含品题或标点折算），两存不裁。

'''
out = []
for i, r in enumerate(rows):
    jdash = '' if r['juan_start'] == r['juan_end'] else '–'
    j2 = '' if r['juan_start'] == r['juan_end'] else str(r['juan_end'])
    out.append(SNIP.format(
        no=r['no'], hui=hui_of(r['no']), j1=r['juan_start'], jdash=jdash, j2=j2,
        cjk=r['cjk'], p=r['p'], lg=r['lg'], l=r['l'],
        share=100.0 * r['cjk'] / TOTAL, total=TOTAL, rank=rank[r['no']],
        prevc=rows[i - 1]['cjk'] if i else 0,
        nextc=rows[i + 1]['cjk'] if i + 1 < len(rows) else 0))

io.open('workspace/cc/snippets.json', 'w', encoding='utf-8', newline='\n').write(
    json.dumps(out, ensure_ascii=False, indent=0))
print('\nsnippets written', len(out))
