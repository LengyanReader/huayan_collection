# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = 'mkquotes.py'
t = open(p, encoding='utf-8').read()
OLD = "    ('q131', 'shishuo_wenxue', '向秀於舊注外爲解義', '遂竊以爲己注。', '世說新語文學；向郭注公案'),\n"
NEW = ("    ('q131', 'shishuo_wenxue', '初，注《莊子》者數十家', '大暢玄風。', '世說新語文學；向秀解莊'),\n"
       "    ('q132', 'shishuo_wenxue', '唯《秋水》、《至樂》二篇未竟而秀卒', '遂竊以爲己注。', '世說新語文學；向郭注公案'),\n")
assert t.count(OLD) == 1
t = t.replace(OLD, NEW, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('split q131')
