# -*- coding: utf-8 -*-
"""還原 web/demo 建站產物，只留列子頁、文章索引與 gap 側欄。"""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
KEEP = {'web/demo/articles/liezi.html',
        'web/demo/articles/index.html',
        'web/demo/tabs/gap.html'}

out = subprocess.run(['git', '-C', ROOT, 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
todo = []
for line in out.splitlines():
    if line.startswith(' M') or line.startswith('??'):
        path = line[3:].strip().strip('"')
        if path not in KEEP:
            todo.append(path)
print('reverting', len(todo))
for i in range(0, len(todo), 40):
    subprocess.run(['git', '-C', ROOT, 'checkout', '--'] + todo[i:i + 40], check=True)
print('remaining:')
print(subprocess.run(['git', '-C', ROOT, 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8'))
