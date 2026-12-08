# -*- coding: utf-8 -*-
"""Register the copied Zhuangzi chapters and fix the Gujinweishu entry."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
mpath = os.path.join(HERE, 'manifest.json')
manifest = json.load(open(mpath, encoding='utf-8'))

COPIES = {
    'zz_01_xiaoyao': '莊子·逍遙遊',
    'zz_07_yingdiwang': '莊子·應帝王',
    'zz_18_zhile': '莊子·至樂',
    'zz_19_dasheng': '莊子·達生',
    'zz_21_tianzifang': '莊子·田子方',
    'zz_28_rangwang': '莊子·讓王',
    'zz_32_lieyukou': '莊子·列禦寇',
    'zz_33_tianxia': '莊子·天下',
}
for key, title in COPIES.items():
    p = os.path.join(SRC, key + '.txt')
    if not os.path.exists(p):
        print('MISSING', p)
        continue
    b = open(p, 'rb').read()
    manifest[key] = {
        'title': title,
        'url': 'https://zh.wikisource.org/wiki/' + title.replace('·', '/'),
        'revid': None,
        'fetched_at': '2026-12-08',
        'chars': len(b.decode('utf-8')),
        'sha256': hashlib.sha256(b).hexdigest(),
        'edition': '維基文庫《莊子》白文（郭慶藩集釋系統以外之通行錄文）',
        'evidence_tier': 'B',
        'usable_for_quotes': True,
        'edition_note': '自 workspace/zhuangzi/sources 快照轉存，原批已回源；此處只作列子旁證。',
        'method': 'copy',
    }

if 'gujinweishu' in manifest:
    manifest['gujinweishu']['usable_for_quotes'] = False
    manifest['gujinweishu']['edition_note'] = (
        '該頁僅為《古今偽書考》總目，未收《列子》條正文；只作線索，不作引文來源。')

json.dump(manifest, open(mpath, 'w', encoding='utf-8', newline='\n'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('manifest entries', len(manifest))
print('usable', sum(1 for v in manifest.values() if v.get('usable_for_quotes')))
