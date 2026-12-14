# -*- coding: utf-8 -*-
"""Keep only the pindu-related build outputs; revert the rest of web/demo."""
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

PIN = re.compile(r'^web/demo/articles/huayan-[a-z0-9-]+-pin\.html$')
EXTRA_PIN = {
    'web/demo/articles/shizhu-miaoyan.html',
    'web/demo/articles/ru-lai-xian-xiang.html',
    'web/demo/articles/puxian-sanmei.html',
    'web/demo/articles/shijie-chengjiu.html',
    'web/demo/articles/huazang-shijie.html',
    'web/demo/articles/piluzhena.html',
    'web/demo/articles/rulai-minghao.html',
}
KEEP_EXACT = {
    'web/demo/articles/huayan-pin-metrics.html',
    'web/demo/articles/huayan-series-outline.html',
    'web/demo/articles/index.html',
    'web/demo/tabs/gap.html',
    'web/demo/data/huayan_nav.js',
}

out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
revert = []
kept = []
for line in out.splitlines():
    code, path = line[:2], line[3:].strip('"')
    if path in KEEP_EXACT or path in EXTRA_PIN or PIN.match(path):
        kept.append(path)
    elif code.strip() == '??':
        subprocess.run(['git', 'clean', '-f', '--', path], check=True)
    else:
        revert.append(path)

if revert:
    subprocess.run(['git', 'checkout', '--'] + revert, check=True)
print('kept', len(kept), 'reverted', len(revert))
