# -*- coding: utf-8 -*-
"""Build site with the HEAD copy of standalone_articles.yaml, then restore the worktree copy."""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
REL = 'data/translation/standalone_articles.yaml'
path = os.path.join(ROOT, REL)
bak = os.path.join(ROOT, 'workspace', 'kongzi', '_sa_work.yaml')

work = open(path, 'rb').read()
open(bak, 'wb').write(work)
head = subprocess.run(['git', 'show', 'HEAD:' + REL], cwd=ROOT,
                      capture_output=True, check=True).stdout
open(path, 'wb').write(head)
try:
    r = subprocess.run([sys.executable, os.path.join('web', 'demo', 'scripts', 'build.py')],
                       cwd=ROOT, capture_output=True)
    lines = [l for l in r.stdout.decode('utf-8', 'replace').splitlines()
             if 'kongzi' in l or 'articles/index' in l or 'gap.html' in l or 'Total:' in l]
    print('\n'.join(lines))
    print('build exit', r.returncode)
    if r.returncode:
        sys.stderr.write(r.stderr.decode('utf-8', 'replace')[-2000:])
finally:
    open(path, 'wb').write(open(bak, 'rb').read())
    os.remove(bak)
    print('restored', len(open(path, 'rb').read()))
