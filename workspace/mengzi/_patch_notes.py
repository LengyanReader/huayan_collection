# -*- coding: utf-8 -*-
p = 'workspace/mengzi/mkquotes.py'
s = open(p, encoding='utf-8').read()
fixes = [
    ("'滕文公下2；枉己不能直人'", "'滕文公下1；枉己不能直人'"),
    ("'離婁下3；詩亡春秋作'", "'離婁下21；詩亡春秋作'"),
    ("'盡心上32；民貴君輕'", "'盡心下14；民貴君輕'"),
    ("'盡心上23；登東山'", "'盡心上24；登東山'"),
    ("'告子下8；什一之征'", "'告子下10；什一之征'"),
]
for a, b in fixes:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
