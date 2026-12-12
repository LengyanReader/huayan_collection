# -*- coding: utf-8 -*-
"""Revert web/demo build artifacts except the Zhang Sanfeng page, index and gap tab."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
KEEP = {'web/demo/articles/zhangsanfeng.html',
        'web/demo/articles/index.html',
        'web/demo/tabs/gap.html'}

out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
todo = []
for line in out.splitlines():
    if line.startswith(' M'):
        path = line[3:].strip().strip('"')
        if path not in KEEP:
            todo.append(path)
print('reverting', len(todo))
for i in range(0, len(todo), 40):
    subprocess.run(['git', 'checkout', '--'] + todo[i:i + 40], check=True)
print('done')
print(subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8'))
