# -*- coding: utf-8 -*-
import re
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'mkquotes.py'
s = open(p, encoding='utf-8').read()
for qid in ['q143', 'q151', 'q161', 'q162', 'q163']:
    s2 = re.sub(r"\n    \('%s',.*?\)," % qid, '', s, count=1)
    assert s2 != s, qid
    s = s2
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('removed 5')
