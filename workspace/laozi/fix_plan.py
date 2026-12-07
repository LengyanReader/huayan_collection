# -*- coding: utf-8 -*-
"""Amend the laozi commit so PLAN.md carries both the L.560 plan block and
the delivery block, while other-batch L.519 lines stay out."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
REL = 'tasks/PLAN.md'


def show(rev):
    return subprocess.run(['git', 'show', '%s:%s' % (rev, REL)], capture_output=True,
                          check=True, cwd=ROOT).stdout.decode('utf-8').replace('\r\n', '\n')


prev = show('HEAD~1')
cur = show('HEAD')
work = open(REL, 'rb').read().decode('utf-8').replace('\r\n', '\n')

delivery = cur[len(prev):]
marker = '### L.560（獨立文章）· 2026-12-04 · 《老子》篇規劃'
i = work.index(marker)
j = work.index(delivery.strip())
plan = work[i:j]
print('plan block chars', len(plan), 'delivery chars', len(delivery))

new = prev + plan + delivery
blob = subprocess.run(['git', 'hash-object', '-w', '--stdin'], input=new.encode('utf-8'),
                      capture_output=True, check=True, cwd=ROOT).stdout.decode().strip()
subprocess.run(['git', 'update-index', '--add', '--cacheinfo', '100644,%s,%s' % (blob, REL)],
               check=True, cwd=ROOT)
print('staged', blob)
