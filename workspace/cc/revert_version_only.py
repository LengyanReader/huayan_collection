# -*- coding: utf-8 -*-
"""Revert web/demo files whose only change is the asset version string."""
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

VER = re.compile(r'v=\d{12}')
out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
revert, keep = [], []
for line in out.splitlines():
    code, path = line[:2], line[3:].strip('"')
    if code.strip() == '??':
        continue
    head = subprocess.run(['git', 'show', 'HEAD:' + path], capture_output=True).stdout.decode('utf-8')
    cur = open(path, encoding='utf-8').read()
    if VER.sub('v=X', head) == VER.sub('v=X', cur):
        revert.append(path)
    else:
        keep.append(path)
print('keep', len(keep), 'revert', len(revert))
if revert:
    subprocess.run(['git', 'checkout', '--'] + revert, check=True)
for p in keep:
    print(' ', p)
