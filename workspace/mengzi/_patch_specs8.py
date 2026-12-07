# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
extra = """    ('q114', 'mengzi_gongsunchou_xia', '千里而見王，是予所欲也', '予不得已也', '公孫丑下12；去齊'),
    ('q115', 'mengzi_jinxin_shang', '天下有道，以道殉身', '未聞以道殉乎人者也', '盡心上42；以身殉道'),
"""
anchor = "    ('q101', 'zouxian_mengzimiao_bei',"
s = s.replace(anchor, extra + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
