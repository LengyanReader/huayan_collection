# -*- coding: utf-8 -*-
"""Report page counts and try to read 卷/篇 headings from OCR-ish text."""
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
import iautil  # noqa: E402

IDS = ['02092062.cn', '02092063.cn', '02092064.cn', '02092065.cn', '02092066.cn',
       '02092067.cn', '02092068.cn', '02092069.cn', '02092070.cn', '02092071.cn',
       '02092072.cn', '02092073.cn', '02092074.cn', '02092075.cn', '02092076.cn',
       '02092077.cn', '02092078.cn', '02092079.cn', '02092080.cn', '02092081.cn',
       '02092082.cn', '02092083.cn',
       '02092140.cn', '02092141.cn', '02092142.cn', '02092143.cn', '02092144.cn',
       '02092145.cn', '02092146.cn', '02092147.cn', '02092148.cn', '02092149.cn']

out = {}
for i in IDS:
    try:
        m = iautil.meta(i)
    except Exception as e:  # noqa: BLE001
        print('ERR', i, e)
        continue
    imgs = [f for f in m['files'] if f['name'].endswith('.jp2.zip')]
    pages = m['metadata'].get('imagecount') or ''
    out[i] = {'title': m['metadata'].get('title'), 'pages': pages}
    print('%-14s %-26s pages=%s' % (i, str(m['metadata'].get('title'))[:26], pages))

json.dump(out, open(r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\primary\pages.json',
                    'w', encoding='utf-8'), ensure_ascii=False, indent=1)
