# -*- coding: utf-8 -*-
import sys
import importlib.util

sys.stdout.reconfigure(encoding='utf-8')
spec = importlib.util.spec_from_file_location('mk', 'mkquotes.py')
mk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mk)
MAN = None
for qid, k, start, end, note in mk.SPECS:
    if qid not in ('q005', 'q009', 'q016', 'q029', 'q034', 'q038', 'q043', 'q052',
                   'q056', 'q057', 'q064', 'q071', 'q082', 'q097'):
        continue
    text = open('sources/%s.txt' % k, encoding='utf-8').read()
    i, ie, m1 = mk.locate(text, start)
    j, je, m2 = mk.find_in(text, end, i)
    je = mk.extend_to_boundary(text, je)
    q = text[i:je]
    print('--- %s %s (%s/%s) %d chars' % (qid, k, m1, m2, len(q)))
    print(q.replace('\n', ' '))
