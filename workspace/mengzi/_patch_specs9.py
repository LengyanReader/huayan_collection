# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
extra = """    ('q116', 'mengzi_gaozi_shang', '心之所同然者何也', '聖人先得我心之所同然耳', '告子上7；心之所同然者理也義也'),
"""
anchor = "    ('q101', 'zouxian_mengzimiao_bei',"
s = s.replace(anchor, extra + anchor, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
