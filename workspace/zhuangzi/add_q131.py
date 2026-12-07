# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = 'mkquotes.py'
t = open(p, encoding='utf-8').read()
OLD = "'莊子闕誤卷首；校勘體例'),\n]\n\nVARIANTS"
NEW = ("'莊子闕誤卷首；校勘體例'),\n"
       "    ('q131', 'shishuo_wenxue', '向秀於舊注外爲解義', '遂竊以爲己注。', '世說新語文學；向郭注公案'),\n"
       "]\n\nVARIANTS")
assert t.count(OLD) == 1
t = t.replace(OLD, NEW, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('added q131')
