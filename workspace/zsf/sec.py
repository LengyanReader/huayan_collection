# -*- coding: utf-8 -*-
"""Print a named section (== head ==) of a source snapshot, or a byte range."""
import sys, re
sys.stdout.reconfigure(encoding='utf-8')

path = sys.argv[1]
name = sys.argv[2] if len(sys.argv) > 2 else None
maxlen = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
t = open(path, encoding='utf-8').read()

if name is None:
    print(t[:maxlen]); sys.exit()

heads = [(m.start(), m.group(1).strip()) for m in re.finditer(r'^==+\s*(.+?)\s*==+$', t, re.M)]
for k, (pos, h) in enumerate(heads):
    if name in h:
        end = heads[k + 1][0] if k + 1 < len(heads) else len(t)
        body = t[pos:end]
        print('### [%s] @%d  len=%d' % (h, pos, len(body)))
        print(body[:maxlen])
        sys.exit()
print('NOT FOUND:', name)
print('heads:', ' | '.join(h for _, h in heads))
