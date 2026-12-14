# -*- coding: utf-8 -*-
import os
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding='utf-8')
allp = [f for f in os.listdir('web/demo/articles') if re.match(r'huayan-[a-z0-9-]+-pin\.html$', f)]
print('total pin pages', len(allp))
out = subprocess.run(['git', 'status', '--porcelain', '--', 'web/demo'],
                     capture_output=True).stdout.decode('utf-8')
mod = {l[3:].strip('"').split('/')[-1] for l in out.splitlines()}
print('changed', len(mod))
print('missing:', sorted(set(allp) - mod))
print('extra:', sorted(mod - set(allp)))
