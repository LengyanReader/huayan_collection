# -*- coding: utf-8 -*-
"""修補 manifest：補 sha256、補莊子旁證的 revid。"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
zz_path = os.path.join(HERE, '..', 'zhuangzi', 'manifest.json')
zz = json.load(open(zz_path, encoding='utf-8')) if os.path.isfile(zz_path) else {}

fixed = 0
for key_, item in manifest.items():
    path = os.path.join(HERE, 'sources', key_ + '.txt')
    if not os.path.isfile(path):
        print('missing', key_)
        continue
    raw = open(path, 'rb').read()
    digest = hashlib.sha256(raw).hexdigest()
    if item.get('sha256') != digest:
        item['sha256'] = digest
        fixed += 1
    text = raw.decode('utf-8')
    if item.get('chars') != len(text):
        print('chars fixed', key_, item.get('chars'), '->', len(text))
        item['chars'] = len(text)
    if item.get('method') == 'copy' and not item.get('revid'):
        src = zz.get(key_)
        if src and src.get('revid'):
            item['revid'] = src['revid']
            item['edition_note'] = (
                item.get('edition_note', '')
                + ' revid 依 workspace/zhuangzi/manifest.json 轉記。').strip()

json.dump(manifest, open(os.path.join(HERE, 'manifest.json'), 'w',
                         encoding='utf-8', newline='\n'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('sha256 updated:', fixed, 'entries:', len(manifest))
