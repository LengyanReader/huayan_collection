# -*- coding: utf-8 -*-
"""Record sha256 for every snapshot in manifest.json (append-only field)."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, 'manifest.json')
manifest = json.load(open(path, encoding='utf-8'))

for key, item in manifest.items():
    p = os.path.join(HERE, 'sources', key + '.txt')
    b = open(p, 'rb').read()
    item['sha256'] = hashlib.sha256(b).hexdigest()
    item['chars'] = len(b.decode('utf-8'))

json.dump(manifest, open(path, 'w', encoding='utf-8', newline='\n'),
          ensure_ascii=False, indent=2, sort_keys=True)
print('updated', len(manifest), 'entries')
