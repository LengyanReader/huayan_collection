# -*- coding: utf-8 -*-
"""Enumerate all volumes of the candidate multi-volume editions."""
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
import iautil  # noqa: E402

TERMS = ['南華真經注疏', '莊子集釋', '莊子集解', '南華真經義海纂微',
         '莊子口義', '莊子翼', '莊子注', '莊子通', '南華真經直音',
         '南華真經章句音義', '莊子鬳齋口義', '纂圖互註南華真經']

for term in TERMS:
    print('##', term)
    try:
        docs = iautil.search(term)
    except Exception as e:  # noqa: BLE001
        print('   ERR', e)
        continue
    for d in docs:
        print('  %-16s %-12s %-10s %s' % (
            d.get('identifier'), str(d.get('date', ''))[:10],
            str(d.get('volume', ''))[:8], (d.get('title') or '')[:52]))
