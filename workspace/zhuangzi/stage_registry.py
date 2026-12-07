# -*- coding: utf-8 -*-
"""Stage data/translation/standalone_articles.yaml as HEAD + zhuangzi entry."""
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
os.chdir(ROOT)
REL = 'data/translation/standalone_articles.yaml'
bak = os.path.join(ROOT, 'workspace', 'zhuangzi', '_sa_work.yaml')

shutil.copyfile(REL, bak)
try:
    subprocess.run([sys.executable, os.path.join('workspace', 'zhuangzi', 'prep_build.py')],
                   check=True, cwd=ROOT)
    subprocess.run(['git', 'add', REL], check=True, cwd=ROOT)
    print('staged', REL, os.path.getsize(REL))
finally:
    shutil.copyfile(bak, REL)
    os.remove(bak)
print('worktree restored', os.path.getsize(REL))
