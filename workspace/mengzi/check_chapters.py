# -*- coding: utf-8 -*-
import os
import re
import sys
import unicodedata
import yaml

sys.stdout.reconfigure(encoding='utf-8')


def key(text):
    return ''.join(ch for ch in text
                   if not ch.isspace() and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


def chapters(path):
    raw = open(path, encoding='utf-8').read()
    parts = re.split(r'(?m)^===\s*(\d+)\s*===\s*$', raw)
    # parts[0] preamble, then num, body, num, body...
    out = []
    for i in range(1, len(parts) - 1, 2):
        out.append((int(parts[i]), parts[i + 1]))
    return out


qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
for q in qs:
    note = (q.get('note') or '').split('；')[0]
    path = os.path.join('workspace/mengzi/sources', q['key'] + '.txt')
    if not os.path.exists(path):
        continue
    kq = key(q['quote'])
    found = None
    for num, body in chapters(path):
        if kq in key(body):
            found = num
            break
    if found is None:
        print('NOMATCH', q['id'], note)
        continue
    m = re.search(r'(\d+)$', note)
    n = int(m.group(1)) if m else None
    if n != found:
        print('DIFF %s note=%s actual=%d' % (q['id'], note, found))
