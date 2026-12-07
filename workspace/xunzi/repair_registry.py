# -*- coding: utf-8 -*-
"""Restore the laozi / zhuangzi / xunzi registry entries into the worktree copy.

The worktree registry predates those three commits and is missing them.
We keep its own edits (L.539 metadata, order) and insert the missing
entries from HEAD, so no later commit can silently drop published articles.
"""
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REL = 'data/translation/standalone_articles.yaml'
PATH = os.path.join(ROOT, REL)

head = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + REL],
                      check=True, capture_output=True).stdout
head = head.replace(b'\r\n', b'\n').decode('utf-8')


def block(text, ident):
    lines = text.split('\n')
    start = next(i for i, l in enumerate(lines) if l == '- id: ' + ident)
    end = start + 1
    while end < len(lines) and not lines[end].startswith('- id: ') \
            and not lines[end].startswith('sources:') and lines[end] != '':
        end += 1
    return '\n'.join(lines[start:end])


with open(PATH, 'rb') as f:
    work = f.read().replace(b'\r\n', b'\n').decode('utf-8')

for ident, anchor in (('xunzi', '- id: mengzi'),
                      ('laozi', '- id: daojia-origins'),
                      ('zhuangzi', '- id: daojia-origins')):
    if '- id: %s\n' % ident in work:
        print('already present:', ident)
        continue
    # insert right after the whole anchor block
    lines = work.split('\n')
    start = next(i for i, l in enumerate(lines) if l == anchor)
    end = start + 1
    while end < len(lines) and not lines[end].startswith('- id: ') \
            and lines[end] != '':
        end += 1
    lines[end:end] = block(head, ident).split('\n') + ['']
    work = '\n'.join(lines)
    print('inserted', ident, 'after', anchor)

ids = re.findall(r'^- id: (\S+)', work, re.M)
assert len(ids) == len(set(ids)), 'duplicate ids'
for need in ('laozi', 'zhuangzi', 'xunzi', 'mengzi'):
    assert need in ids, need
print('entries now', len(ids))

with open(PATH, 'wb') as f:
    f.write(work.replace('\n', '\r\n').encode('utf-8'))
print('wrote', PATH)
