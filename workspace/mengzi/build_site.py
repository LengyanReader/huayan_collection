# -*- coding: utf-8 -*-
"""Build site with HEAD standalone_articles.yaml + the new mengzi entry (avoids L.539 worktree edits)."""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
REL = 'data/translation/standalone_articles.yaml'
path = os.path.join(ROOT, REL)
bak = os.path.join(ROOT, 'workspace', 'mengzi', '_sa_work.yaml')

work = open(path, 'rb').read().decode('utf-8').replace('\r\n', '\n')
start = work.index('- id: mengzi\n')
end = work.index('- id: daojia-origins\n', start)
block = work[start:end]
open(bak, 'wb').write(open(path, 'rb').read())

head = subprocess.run(['git', 'show', 'HEAD:' + REL], cwd=ROOT,
                      capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
anchor = '- id: daojia-origins\n'
assert anchor in head
head = head.replace(anchor, block + anchor, 1)
open(path, 'wb').write(head.encode('utf-8'))
try:
    r = subprocess.run([sys.executable, os.path.join('web', 'demo', 'scripts', 'build.py')],
                       cwd=ROOT, capture_output=True)
    out = r.stdout.decode('utf-8', 'replace').splitlines()
    lines = [l for l in out if 'mengzi' in l or 'articles/index' in l or 'gap.html' in l or 'Total:' in l]
    print('\n'.join(lines))
    print('build exit', r.returncode)
    if r.returncode:
        sys.stderr.write(r.stderr.decode('utf-8', 'replace')[-3000:])
finally:
    open(path, 'wb').write(open(bak, 'rb').read())
    os.remove(bak)
    print('restored', len(open(path, 'rb').read()))
