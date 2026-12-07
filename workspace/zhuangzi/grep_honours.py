# -*- coding: utf-8 -*-
import sys
import os
import glob

sys.stdout.reconfigure(encoding='utf-8')
PATTERNS = ['南華真人', '微妙元通', '南華真君', '封莊子', '莊子爲南華', '南華']
for p in sorted(glob.glob('sources/*.txt')):
    if '.wiki.' in p:
        continue
    t = open(p, encoding='utf-8').read()
    hits = []
    for pat in PATTERNS:
        i = t.find(pat)
        if i >= 0:
            hits.append((pat, t[max(0, i - 60):i + 80].replace('\n', ' ')))
    if hits:
        print('==', os.path.basename(p))
        for pat, ctx in hits[:4]:
            print('   [%s] %s' % (pat, ctx))
