# -*- coding: utf-8 -*-
"""為每個 @@qNNN@@ 佔位符找出正文按語所引短句，並在快照中定位候選段落。"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
keys = [k for k, v in manifest.items() if v.get('usable_for_quotes')]
texts = {}
for k in keys:
    p = os.path.join(SRC, k + '.txt')
    if os.path.isfile(p):
        texts[k] = open(p, encoding='utf-8').read()

def flat(s):
    return re.sub(r'[\s\u200b]+', '', s)

flat_texts = {k: flat(v) for k, v in texts.items()}

parts = []
for f in sorted(os.listdir(os.path.join(HERE, 'parts'))):
    if f.endswith('.md'):
        parts.append((f, open(os.path.join(HERE, 'parts', f), encoding='utf-8').read()))

rows = []
for fname, body in parts:
    for m in re.finditer(r'@@(q\d{3})@@', body):
        qid = m.group(1)
        after = body[m.end():m.end() + 320]
        before = body[max(0, m.start() - 200):m.start()]
        phrases = re.findall(r'「([^」]{2,30})」', after)
        rows.append((qid, fname, before, after, phrases))

for qid, fname, before, after, phrases in rows:
    scored = []
    for k, ft in flat_texts.items():
        hits = [p for p in phrases if flat(p) in ft]
        if hits:
            scored.append((sum(len(h) for h in hits), k, hits))
    scored.sort(reverse=True)
    print('=' * 20, qid, fname)
    print('  BEFORE:', before.replace('\n', ' ')[-90:])
    print('  AFTER :', after.replace('\n', ' ')[:110])
    if not scored:
        print('  ?? no phrase match')
        continue
    for _, k, hits in scored[:3]:
        ft = flat_texts[k]
        pos = ft.find(flat(hits[0]))
        print('  KEY %s  hits=%d %s' % (k, len(hits), '/'.join(hits[:3])))
        print('      ...%s...' % ft[max(0, pos - 90):pos + 220])
