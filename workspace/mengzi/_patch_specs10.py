# -*- coding: utf-8 -*-
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
s = s.replace("'心之所同然者何也'", "'心之所同然者，何也'")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
