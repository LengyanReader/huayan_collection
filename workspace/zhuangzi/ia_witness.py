# -*- coding: utf-8 -*-
"""Search Internet Archive for facsimiles of the non-Zhuangzi witnesses."""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
import iautil  # noqa: E402

TERMS = [
    '史記', '漢書', '隋書', '新唐書', '宋史', '通志', '唐會要', '舊唐書',
    '朱子語類', '世說新語', '荀子', '淮南子', '阮籍集', '阮步兵集',
    '歷世真仙體道通鑑', '莊子內篇註', '憨山', '王闓運', '船山遺書',
    '莊子集釋', '莊子集解', '南華真經', '道藏',
]

out = {}
for term in TERMS:
    try:
        docs = iautil.search(term, rows=40)
    except Exception as e:  # noqa: BLE001
        print('##', term, 'ERR', e)
        continue
    keep = []
    for d in docs:
        t = d.get('title') or ''
        med = d.get('mediatype')
        keep.append({'id': d['identifier'], 'title': t,
                     'creator': d.get('creator'), 'date': d.get('date')})
    out[term] = keep
    print('##', term, len(keep))
    for k in keep[:12]:
        print('   %-22s %-6s %s' % (k['id'], str(k['date'])[:4], k['title'][:48]))

json.dump(out, open(r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\primary\ia_candidates.json',
                    'w', encoding='utf-8'), ensure_ascii=False, indent=0)
