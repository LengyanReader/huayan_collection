# -*- coding: utf-8 -*-
"""Download _djvu.txt snapshots for the Zhuangzi primary/secondary edition set."""
import concurrent.futures as cf
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, r'C:\DA_Practice\huayan_collection\workspace\zhuangzi')
import iautil  # noqa: E402

BASE = r'C:\DA_Practice\huayan_collection\workspace\zhuangzi\primary'

SETS = {
    'nanhua_zhushu': [('02092062.cn', 1), ('02092063.cn', 2), ('02092064.cn', 3),
                      ('02092065.cn', 4), ('02092066.cn', 5), ('02092067.cn', 6),
                      ('02092068.cn', 7), ('02092069.cn', 8), ('02092070.cn', 9),
                      ('02092071.cn', 10), ('02092072.cn', 11), ('02092073.cn', 12),
                      ('02092074.cn', 13), ('02092075.cn', 14), ('02092076.cn', 15),
                      ('02092077.cn', 16), ('02092078.cn', 17), ('02092079.cn', 18),
                      ('02092080.cn', 19), ('02092081.cn', 20), ('02092082.cn', 21),
                      ('02092083.cn', 22)],
    'zhuangzi_jishi': [('02092140.cn', 1), ('02092141.cn', 2), ('02092142.cn', 3),
                       ('02092143.cn', 4), ('02092144.cn', 5), ('02092145.cn', 6),
                       ('02092146.cn', 7), ('02092147.cn', 8), ('02092148.cn', 9),
                       ('02092149.cn', 10)],
    'zhuangzi_jijie': [('02092150.cn', 1), ('02092151.cn', 2), ('02092152.cn', 3),
                       ('02092153.cn', 4), ('02092154.cn', 5)],
    'zhuangzi_kouyi': [('06048970.cn', 1), ('06048971.cn', 2), ('06048972.cn', 3),
                       ('06048973.cn', 4), ('06048974.cn', 5), ('06048976.cn', 7),
                       ('06048977.cn', 8), ('06048978.cn', 10)],
    'zhuangzi_yi': [('06048979.cn', 1), ('06048980.cn', 2), ('06048981.cn', 3),
                    ('06048982.cn', 4), ('06048983.cn', 5), ('06048984.cn', 6),
                    ('06048985.cn', 7)],
    'guoxiang_zhu': [('06048962.cn', 1), ('06048963.cn', 3), ('06048964.cn', 7),
                     ('06048965.cn', 9)],
    'zhuangzi_tong': [('02092103.cn', 1), ('02092104.cn', 2), ('02092105.cn', 3),
                      ('02092106.cn', 4), ('02092107.cn', 5), ('02092108.cn', 6),
                      ('02092109.cn', 7), ('02092110.cn', 8), ('02092111.cn', 9)],
    'zhuangzi_tongyi': [('02092084.cn', 1), ('02092085.cn', 2), ('02092086.cn', 3),
                        ('02092087.cn', 4), ('02092088.cn', 5), ('02092089.cn', 6),
                        ('02092090.cn', 7), ('02092091.cn', 8), ('02092092.cn', 9),
                        ('02092093.cn', 10)],
}

jobs = []
for key, vols in SETS.items():
    for ident, n in vols:
        jobs.append((key, ident, n))

manifest = {}
if os.path.exists(os.path.join(BASE, 'index.json')):
    manifest = json.load(open(os.path.join(BASE, 'index.json'), encoding='utf-8'))


def work(job):
    key, ident, n = job
    dest = os.path.join(BASE, key, '%s_%02d.txt' % (key, n))
    try:
        m = iautil.meta(ident)
        files = [f['name'] for f in m['files'] if f['name'].endswith('_djvu.txt')]
        if not files:
            return (job, None, 'no djvu.txt')
        iautil.download(ident, files[0], dest)
        md = m['metadata']
        rec = {'set': key, 'vol': n, 'identifier': ident,
               'title': md.get('title'), 'creator': md.get('creator'),
               'publisher': md.get('publisher'), 'date': md.get('date'),
               'desc': md.get('description'), 'txt': os.path.basename(dest),
               'bytes': os.path.getsize(dest)}
        return (job, rec, None)
    except Exception as e:  # noqa: BLE001
        return (job, None, repr(e))


with cf.ThreadPoolExecutor(max_workers=4) as ex:
    for job, rec, err in ex.map(work, jobs):
        key, ident, n = job
        if err:
            print('ERR %-16s %-16s %s' % (key, ident, err))
        else:
            manifest[ident] = rec
            print('OK  %-16s %-16s %8d  %s' % (key, ident, rec['bytes'],
                                               str(rec['title'])[:40]))

os.makedirs(BASE, exist_ok=True)
with open(os.path.join(BASE, 'index.json'), 'w', encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)
print('total', len(manifest))
