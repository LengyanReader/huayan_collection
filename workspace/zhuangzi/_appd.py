# -*- coding: utf-8 -*-
import io
import sys
from collections import OrderedDict

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = r'C:\DA_Practice\huayan_collection\workspace\zhuangzi'
q = yaml.safe_load(io.open(HERE + r'\quotes.yaml', encoding='utf-8'))
CN = {}
_d = '〇一二三四五六七八九'
for n in range(1, 36):
    if n < 10:
        CN[n] = _d[n]
    elif n == 10:
        CN[n] = '十'
    elif n < 20:
        CN[n] = '十' + _d[n % 10]
    else:
        CN[n] = _d[n // 10] + '十' + (_d[n % 10] if n % 10 else '')

PIAN = [
    ('逍遙遊', '內', 1), ('齊物論', '內', 2), ('養生主', '內', 4),
    ('人間世', '內', 5), ('德充符', '內', 6), ('大宗師', '內', 7),
    ('應帝王', '內', 9), ('駢拇', '外', 10), ('馬蹄', '外', 11),
    ('胠篋', '外', 12), ('在宥', '外', 13), ('天地', '外', 14),
    ('天道', '外', 15), ('天運', '外', 16), ('刻意', '外', 17),
    ('繕性', '外', 18), ('秋水', '外', 19), ('至樂', '外', 20),
    ('達生', '外', 21), ('山木', '外', 22), ('田子方', '外', 23),
    ('知北遊', '外', 24), ('庚桑楚', '雜', 25), ('徐无鬼', '雜', 26),
    ('則陽', '雜', 27), ('外物', '雜', 28), ('寓言', '雜', 29),
    ('讓王', '雜', 30), ('盜跖', '雜', 31), ('說劍', '雜', 32),
    ('漁父', '雜', 33), ('列禦寇', '雜', 34), ('天下', '雜', 35),
]
VOL2PIAN = {}
for name, wai, vol in PIAN:
    VOL2PIAN[vol] = name

rows = []
for name, grp, vol in PIAN:
    qs = [x for x in q if x['bib'] == '《莊子・%s》' % name]
    n = len(qs)
    tot = sum(len(x['quote']) for x in qs)
    rows.append('| %s | %s | %s | %d | %d |' % (name, grp, CN[vol], n, tot))

tbl = ('| 篇 | 內外雜 | 道藏卷 | 本文引文 | 字數 |\n|---|---|---|---:|---:|\n'
       + '\n'.join(rows))
print(tbl)
print()
# 段校 aggregate
agg = {}
for x in q:
    if x.get('seg'):
        h, t = x['seg'].split('/')
        a = agg.setdefault(x['bib'], [0, 0])
        a[0] += int(h)
        a[1] += int(t)
print('seg agg by bib:')
for k, v in agg.items():
    print(k, '%d/%d' % tuple(v))
