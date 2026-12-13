# -*- coding: utf-8 -*-
"""Revert build fallout under web/demo, keeping the pages whose content really changed."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

KEEP = {
    'web/demo/articles/daozang-tongkao.html',
    'web/demo/articles/index.html',
}

out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
revert = []
remove = []
for line in out.splitlines():
    code, path = line[:2], line[3:].strip('"')
    if path in KEEP:
        continue
    if code.strip() == '??':
        remove.append(path)
    else:
        revert.append(path)

print('keep', len(KEEP), 'revert', len(revert), 'remove', len(remove))
if revert:
    subprocess.run(['git', 'checkout', '--'] + revert, check=True)
for p in remove:
    subprocess.run(['git', 'clean', '-f', '--', p], check=True)
print('done')
