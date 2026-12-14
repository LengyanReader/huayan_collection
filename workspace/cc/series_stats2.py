# -*- coding: utf-8 -*-
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')
rows = json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))
TOTAL = sum(r['cjk'] for r in rows)

HUI = [('第一会', 1, 6), ('第二会', 7, 12), ('第三会', 13, 18), ('第四会', 19, 22),
       ('第五会', 23, 25), ('第六会', 26, 26), ('第七会', 27, 37), ('第八会', 38, 38),
       ('第九会', 39, 39)]
print('--- hui sums ---')
for name, a, b in HUI:
    sel = [r for r in rows if a <= r['no'] <= b]
    print(name, len(sel), sum(r['cjk'] for r in sel), '%.1f%%' % (100 * sum(r['cjk'] for r in sel) / TOTAL))

print('--- top5 share ---')
top = sorted(rows, key=lambda r: -r['cjk'])[:5]
s = sum(r['cjk'] for r in top)
print([(r['no'], r['cjk']) for r in top], s, '%.1f%%' % (100 * s / TOTAL))
print('tail 20 share', '%.1f%%' % (100 * sum(sorted(r['cjk'] for r in rows)[:20]) / TOTAL))

print('--- verse density (l per 1000 CJK) ---')
dens = sorted(rows, key=lambda r: -r['l'] * 1000.0 / r['cjk'])
for r in dens[:8]:
    print(r['no'], r['title'], r['l'], r['cjk'], '%.1f' % (r['l'] * 1000.0 / r['cjk']))
print('--- pure prose (lg=0) ---')
print([r['no'] for r in rows if r['lg'] == 0])
print('--- pure verse-ish (p<=4) ---')
print([(r['no'], r['p'], r['lg'], r['l']) for r in rows if r['p'] <= 4])

print('--- c60 total ---')
tot60 = 0
for p in range(1, 35):
    d = json.load(io.open('web/demo/data/sutra/c60/p%03d.json' % p, encoding='utf-8'))
    n = sum(len(CJK.findall(x)) for seg in d['segs'] for x in seg['paras'])
    tot60 += n
print('c60 CJK', tot60, 'pins', 34)
print('ratio 60/80', round(100.0 * tot60 / TOTAL, 1))
print('--- juan span max ---')
for r in sorted(rows, key=lambda r: -(r['juan_end'] - r['juan_start']))[:5]:
    print(r['no'], r['title'], r['juan_start'], r['juan_end'], r['juan_end'] - r['juan_start'] + 1)
