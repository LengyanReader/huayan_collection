# -*- coding: utf-8 -*-
"""Revert every web/demo change except the eight L.572 pin pages."""
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

KEEP = {
    'web/demo/articles/huayan-shengyemotiangong-pin.html',
    'web/demo/articles/huayan-yemogongzhongjizan-pin.html',
    'web/demo/articles/huayan-shixing-pin.html',
    'web/demo/articles/huayan-shiwujincang-pin.html',
    'web/demo/articles/huayan-shihuiuxiang-pin.html',
    'web/demo/articles/huayan-fobusiyi-pin.html',
    'web/demo/articles/huayan-rlchuxian-pin.html',
    'web/demo/articles/huayan-lishijian-pin.html',
}
out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
revert = []
for line in out.splitlines():
    code, path = line[:2], line[3:].strip('"')
    if path in KEEP:
        continue
    if code.strip() == '??':
        subprocess.run(['git', 'clean', '-f', '--', path], check=True)
    else:
        revert.append(path)
print('revert', len(revert))
if revert:
    subprocess.run(['git', 'checkout', '--'] + revert, check=True)
