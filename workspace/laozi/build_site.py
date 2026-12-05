# -*- coding: utf-8 -*-
"""Build site with HEAD standalone_articles.yaml + the laozi entry (avoids other-batch worktree edits)."""
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
REL = 'data/translation/standalone_articles.yaml'
path = os.path.join(ROOT, REL)
bak = os.path.join(ROOT, 'workspace', 'laozi', '_sa_work.yaml')
tmp = os.path.join(ROOT, 'workspace', 'laozi', 'standalone_head.yaml')

shutil.copyfile(path, bak)
shutil.copyfile(tmp, path)
try:
    r = subprocess.run([sys.executable, os.path.join('web', 'demo', 'scripts', 'build.py')],
                       cwd=ROOT, capture_output=True)
    out = r.stdout.decode('utf-8', 'replace').splitlines()
    lines = [l for l in out if 'laozi' in l or 'articles/index' in l or 'gap.html' in l
             or 'Total:' in l or 'error' in l.lower()]
    print('\n'.join(lines))
    print('build exit', r.returncode)
    if r.returncode:
        sys.stderr.write(r.stderr.decode('utf-8', 'replace')[-3000:])
finally:
    shutil.copyfile(bak, path)
    os.remove(bak)
    print('restored', os.path.getsize(path))
