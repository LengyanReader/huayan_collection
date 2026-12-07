# -*- coding: utf-8 -*-
"""Stage tasks/PLAN.md as HEAD + the L.561 planning block + the delivery bullet.

The worktree PLAN also carries another batch's L.519 sections, which must stay
out of this commit.
"""
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
os.chdir(ROOT)
REL = 'tasks/PLAN.md'

head = subprocess.run(['git', 'show', 'HEAD:' + REL], capture_output=True,
                      check=True).stdout.decode('utf-8')
work = io.open(REL, encoding='utf-8').read()

start = work.index('### L.561（獨立文章）· 2026-12-05 · 《莊子》篇規劃')
end = work.index('- **交付（2026-12-06）**', start)
block = work[start:end].rstrip('\n')
deliver = work[end:].strip()

new = head.rstrip('\n') + '\n\n' + block + '\n\n' + deliver + '\n'
assert new.count('L.519') == head.count('L.519'), 'L.519 leaked in'
assert '### L.561' in new and '交付（2026-12-06）' in new

blob = subprocess.run(['git', 'hash-object', '-w', '--stdin'],
                      input=new.encode('utf-8'), capture_output=True,
                      check=True).stdout.decode().strip()
subprocess.run(['git', 'update-index', '--add', '--cacheinfo',
                '100644,%s,%s' % (blob, REL)], check=True)
print('staged', REL, len(new), 'bytes')
