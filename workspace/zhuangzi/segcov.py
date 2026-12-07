# -*- coding: utf-8 -*-
"""Segment-level check: split each quote at punctuation and test every
segment against the assigned 道藏 卷.  This survives the 分經注 interleaving.
"""
import io
import json
import os
import re
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

FOLD = {
    '爲': '为', '為': '为', '無': '无', '眞': '真', '鯤': '鲲', '於': '于',
    '旣': '既', '著': '着', '衆': '众', '眾': '众', '敎': '教', '內': '内',
    '說': '说', '説': '说', '徳': '德', '虛': '虚', '氣': '气', '閒': '闲',
    '閑': '闲', '間': '间', '處': '处', '萬': '万', '與': '与', '體': '体',
    '聖': '圣', '從': '从', '辭': '辞', '實': '实', '別': '别', '敘': '叙',
    '歎': '叹', '嘆': '叹', '遊': '游', '徧': '遍', '訛': '讹', '闚': '窥',
    '敍': '叙', '鉤': '钩', '鉤': '钩',
}
SPLIT = re.compile(r'[。，；：？！、」』）)]+')
STRIP = re.compile(r'[〔〕\[\]（）()「『《》〈〉,.;:?!\s—－\-·．“”‘’…]')


def norm(s):
    s = STRIP.sub('', s)
    return ''.join(FOLD.get(c, c) for c in s)


vols = {n: norm(io.open(os.path.join(SRC, 'nanzhua_zhushu_%02d.txt' % n),
                        encoding='utf-8').read()) for n in range(1, 36)}
rep = {r['id']: r for r in json.load(open(os.path.join(HERE, 'vol_report.json'),
                                          encoding='utf-8'))}
quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))

out = {}
bad = []
for q in quotes:
    vol = rep[q['id']]['vol']
    if not vol:
        continue
    txt = vols[vol]
    segs = [norm(s) for s in SPLIT.split(q['quote'])]
    segs = [s for s in segs if len(s) >= 3]
    if not segs:
        continue
    hit = [s for s in segs if s in txt]
    miss = [s for s in segs if s not in txt]
    out[q['id']] = {'vol': vol, 'n': len(segs), 'hit': len(hit),
                    'miss': miss[:6]}
    if miss:
        bad.append((q['id'], q['key'], vol, len(hit), len(segs), miss[:3]))

json.dump(out, open(os.path.join(HERE, 'segcov.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=0)

fullv = sum(1 for v in out.values() if not v['miss'])
print('quotes with all segments found: %d / %d' % (fullv, len(out)))
for b in bad:
    print('  %-6s %-22s v%-2d %d/%d  miss=%s' % (b[0], b[1], b[2], b[3], b[4], b[5]))
