# -*- coding: utf-8 -*-
import io

p = r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\witness.py'
t = io.open(p, encoding='utf-8').read()
pairs = [
    ("'道藏本《南華真經註疏》卷%d' % vol",
     "'道藏本《南華真經註疏》卷%s' % cn(vol)"),
    ("'%s；道藏本卷%d' % (SHORT.get(key, '《莊子・%s》' % PIAN_VOL[key][0]), vol)",
     "'%s；道藏本卷%s' % (SHORT.get(key, '《莊子・%s》' % PIAN_VOL[key][0]), cn(vol))"),
    ("'正統道藏本《南華真經註疏》卷%d' % vol",
     "'正統道藏本《南華真經註疏》卷%s' % cn(vol)"),
    ("'edition': '維基文庫白文（底本未署）；道藏本《南華真經註疏》卷%d 經文' % vol",
     "'edition': '維基文庫白文（底本未署）；道藏本《南華真經註疏》卷%s 經文' % cn(vol)"),
    ("'已按分段與道藏本卷%d 經文比對（%d/%d 段見）。'",
     "'已按分段與道藏本卷%s 經文比對（%d/%d 段見）。'"),
    ("'冊次待核〔待核〕。' % (vol, tot_h, tot_n)",
     "'冊次待核〔待核〕。' % (cn(vol), tot_h, tot_n)"),
]
for a, b in pairs:
    if a not in t:
        print('MISS', a[:50])
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('patched')
