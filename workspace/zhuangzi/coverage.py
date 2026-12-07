# -*- coding: utf-8 -*-
"""Report window coverage of every quote against its assigned 道藏 卷."""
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
    '聖': '圣', '從': '从', '辭': '辞', '實': '实', '別': '别', '敍': '叙',
    '敘': '叙', '歎': '叹', '嘆': '叹', '遊': '游', '游': '游', '徧': '遍',
    '徧': '遍', '譌': '讹', '訛': '讹', '闚': '窥', '窺': '窥',
}
PUNCT = re.compile(r'[〔〕\[\]（）()「」『』《》〈〉、，。；：？！,.;:?!\s—－\-·．“”‘’…]')


def norm(s):
    s = PUNCT.sub('', s)
    return ''.join(FOLD.get(c, c) for c in s)


vols = {n: norm(io.open(os.path.join(SRC, 'nanzhua_zhushu_%02d.txt' % n),
                        encoding='utf-8').read()) for n in range(1, 36)}
rep = {r['id']: r for r in json.load(open(os.path.join(HERE, 'vol_report.json'),
                                          encoding='utf-8'))}
quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))

low = []
tot = {'full': 0, 'part': 0, 'none': 0}
for q in quotes:
    nq = norm(q['quote'])
    vol = rep[q['id']]['vol']
    if not vol:
        continue
    txt = vols[vol]
    wins = [nq[i:i + 6] for i in range(0, max(1, len(nq) - 5), 3)]
    hit = sum(1 for w in wins if w in txt)
    rate = hit / len(wins) if wins else 0
    q['_cov'] = round(rate, 2)
    if rate >= 0.999:
        tot['full'] += 1
    elif rate > 0:
        tot['part'] += 1
        low.append((q['id'], q['key'], q['_cov'], q['quote'][:26]))
    else:
        tot['none'] += 1
        low.append((q['id'], q['key'], 0.0, q['quote'][:26]))

print('full', tot['full'], 'partial', tot['part'], 'none', tot['none'])
for x in low:
    print('  %-6s %-22s %.2f  %s' % x)
json.dump({q['id']: q.get('_cov') for q in quotes},
          open(os.path.join(HERE, 'cov.json'), 'w', encoding='utf-8'), indent=0)
