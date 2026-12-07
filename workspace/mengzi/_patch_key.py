# -*- coding: utf-8 -*-
for p in ('workspace/mengzi/verify_quotes.py', 'workspace/mengzi/_diff.py'):
    s = open(p, encoding='utf-8').read()
    s = s.replace("startswith(('P', 'Z'))", "startswith(('P', 'Z', 'S'))")
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
