# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ("('q063', 'mengzi_jinxin_shang', '仰不愧於天', '俯不怍於人', '盡心上20；三樂之一'),",
     "('q063', 'mengzi_jinxin_shang', '君子有三樂', '得天下英才而教育之，三樂也', '盡心上20；君子三樂'),"),
]
for a, b in pairs:
    if a not in s:
        print('MISS', a[:50])
    s = s.replace(a, b)
extra = """    ('q112', 'sishu_mengzi_xushuo', '按史記：「梁惠王之三十五年乙酉', '又未知孰是也', '朱子孟子序說；至梁與伐燕年代兩說'),
    ('q113', 'mengzi_zhushu_tici', '可謂直而不倨，曲而不屈，命世亞聖之大才者也', '命世亞聖之大才者也', '趙岐題辭；亞聖之稱'),
"""
anchor = "    ('q101', 'zouxian_mengzimiao_bei',"
s = s.replace(anchor, extra + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('patch6 ok')
