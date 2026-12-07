# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
anchor = "    ('q101', 'zouxian_mengzimiao_bei',"
extra = """    ('q102', 'mengzi_gaozi_shang', '心之官則思', '不思則不得也', '告子上15；大體小體'),
    ('q103', 'mengzi_lilou_xia', '君之視臣如手足', '則臣視君如寇讎', '離婁下3；君臣相對'),
    ('q104', 'mengzi_wanchang_shang', '故說《詩》者', '是為得之', '萬章上4；以意逆志'),
    ('q105', 'mengzi_tengwengong_xia', '予豈好辯哉', '予不得已也', '滕文公下9；好辯之不得已'),
    ('q106', 'mengzi_tengwengong_shang', '方里而井', '同養公田', '滕文公上3；井田'),
    ('q107', 'mengzi_gaozi_xia', '什一，去關市之征', '以待來年然後已', '告子下8；什一之征'),
    ('q108', 'mengzi_tengwengong_xia', '後車數十乘', '不亦泰乎', '滕文公下4；後車從者'),
    ('q109', 'jiutangshu_liyi_4', '以顏子亞聖', '以書于石', '舊唐書；顏子亞聖之稱'),
    ('q110', 'songshi_lizhi_8', '詔以樂正子配享', '子叔承陽伯', '宋史；政和五年孟子廟從祀名單'),
"""
if anchor not in s:
    print('anchor missing')
else:
    s = s.replace(anchor, extra + anchor, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('appended')
