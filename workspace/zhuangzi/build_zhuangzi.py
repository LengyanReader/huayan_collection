# -*- coding: utf-8 -*-
"""Build the demo site with HEAD registry + zhuangzi entry, then restore worktree."""
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
REL = 'data/translation/standalone_articles.yaml'
path = os.path.join(ROOT, REL)
bak = os.path.join(ROOT, 'workspace', 'zhuangzi', '_sa_work.yaml')

shutil.copyfile(path, bak)
try:
    subprocess.run([sys.executable, os.path.join(ROOT, 'workspace', 'zhuangzi', 'prep_build.py')],
                   check=True, cwd=ROOT)
    r = subprocess.run([sys.executable, os.path.join('web', 'demo', 'scripts', 'build.py')],
                       cwd=ROOT, capture_output=True)
    out = r.stdout.decode('utf-8', 'replace').splitlines()
    for l in out:
        if any(k in l for k in ('zhuangzi', 'articles/index', 'gap.html', 'Total:', 'rror')):
            print(l)
    print('build exit', r.returncode)
    if r.returncode:
        sys.stderr.write(r.stderr.decode('utf-8', 'replace')[-3000:])
finally:
    shutil.copyfile(bak, path)
    os.remove(bak)
    print('restored', os.path.getsize(path))
