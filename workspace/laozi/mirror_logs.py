# -*- coding: utf-8 -*-
"""Mirror the committed log block into the worktree copies.

Commit holds HEAD~1 + our block; worktree holds HEAD~1 + other-batch edits.
Append our block to the worktree so future worktree commits keep it.
"""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'

for rel in ['tasks/PLAN.md', 'tasks/PROGRESS.md', '.harness/ledger.md',
            'docs/工程治理/next-phase-plan.md']:
    prev = subprocess.run(['git', 'show', 'HEAD~1:' + rel], capture_output=True,
                          check=True, cwd=ROOT).stdout.decode('utf-8').replace('\r\n', '\n')
    cur = subprocess.run(['git', 'show', 'HEAD:' + rel], capture_output=True,
                         check=True, cwd=ROOT).stdout.decode('utf-8').replace('\r\n', '\n')
    assert cur.startswith(prev), rel
    tail = cur[len(prev):]
    if not tail:
        print('no tail', rel)
        continue
    raw = open(rel, 'rb').read()
    text = raw.decode('utf-8')
    crlf = '\r\n' in text
    norm = text.replace('\r\n', '\n')
    if not norm.endswith('\n'):
        norm += '\n'
    if tail.strip() and tail.strip() in norm:
        print('already present', rel)
        continue
    out = norm + tail
    data = out.replace('\n', '\r\n') if crlf else out
    open(rel, 'wb').write(data.encode('utf-8'))
    print('appended', rel, len(tail), 'crlf' if crlf else 'lf')
