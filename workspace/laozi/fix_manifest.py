# -*- coding: utf-8 -*-
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
p = 'workspace/laozi/manifest.json'
m = json.load(open(p, encoding='utf-8'))
changes = {
    'laozi_boshu_jia': ('帛書甲本正文被 sectionlabel 吞沒，僅存章題骨架；不可引。', False),
    'laozi_boshu_yi': ('帛書乙本正文被 sectionlabel 吞沒，僅存章題骨架；不可引。', False),
    'hanshan_zhu': ('頁面為 13 字 stub；改用 hanshan_shang／hanshan_xia。', False),
    'houhanshu_xiangkai': ('襄楷奏疏正文在代本中為空，僅存標題與少量前文；不可引。', False),
    'songshi_lizhi_8': ('卷105 禮志八實為文宣王廟，非老子祀典；不可引。', False),
}
for k, (note, usable) in changes.items():
    m[k]['usable_for_quotes'] = usable
    m[k]['edition_note'] = note
json.dump(m, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('updated', len(changes))
for k in m:
    if k in changes:
        print(k, m[k]['usable_for_quotes'])
