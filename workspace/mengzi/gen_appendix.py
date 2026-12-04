# -*- coding: utf-8 -*-
import re
import sys
import unicodedata
import yaml

sys.stdout.reconfigure(encoding='utf-8')


def key(text):
    return ''.join(ch for ch in text
                   if not ch.isspace() and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


art = open('docs/宗派研究/孟子：性善、仁政與士的尊嚴.md', encoding='utf-8').read()
chunks = art.split('\n## ')
heads = []
for i, c in enumerate(chunks):
    title = c.split('\n', 1)[0].strip()
    heads.append((title, key(c)))

qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
rows = []
for q in qs:
    note = q.get('note') or ''
    loc = note.split('；')[0].strip()
    m = re.match(r'^(.+?)(\d+)$', loc)
    if m and '卷' not in loc:
        pian, zhang = m.group(1), m.group(2)
    else:
        pian, zhang = (('史記卷七十四' if loc == '史記卷74' else loc), '')
    kq = key(q['quote'])
    sec = '—'
    for title, kc in heads:
        if kq in kc:
            sec = title.split('：')[0].split('　')[0]
            break
    lead = re.sub(r'\s+', '', q['quote'])[:16]
    rows.append((pian, zhang, sec, lead, q['chars']))

# order by 篇 order of appearance
order = []
for r in rows:
    if r[0] not in order:
        order.append(r[0])
rows.sort(key=lambda r: (order.index(r[0]), int(r[1]) if r[1].isdigit() else 0))

out = ['| 篇 | 章 | 所在節 | 引文起句 | 字數 |', '|---|---|---|---|---:|']
for pian, zhang, sec, lead, chars in rows:
    out.append('| %s | %s | %s | %s… | %d |' % (pian, zhang, sec, lead, chars))
open('workspace/mengzi/appendix_b.md', 'w', encoding='utf-8').write('\n'.join(out))
print('rows', len(rows))
print('\n'.join(out[:8]))
