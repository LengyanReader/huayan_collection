# -*- coding: utf-8 -*-
import sys
import yaml
sys.stdout.reconfigure(encoding='utf-8')

qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
bad = []
for q in qs:
    txt = q['quote']
    for token in ('zh:', 'zh-', 'frameless', '{{', '}}', '<', '>', 'FILE', 'File:', 'Category:', '|'):
        if token in txt:
            bad.append((q['id'], token))
lines = []
lines.append('total %d chars %d' % (len(qs), sum(q['chars'] for q in qs)))
for b in bad:
    lines.append('RESIDUE %s' % (b,))
lines.append('-' * 60)
for q in qs:
    lines.append('%s|%s|%d' % (q['id'], q['key'], q['chars']))
    lines.append(q['quote'])
    lines.append('')
open('workspace/mengzi/_dump.txt', 'w', encoding='utf-8').write('\n'.join(lines))
print('done', len(bad))
