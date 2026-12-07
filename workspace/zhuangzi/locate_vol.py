# -*- coding: utf-8 -*-
"""Assign every quote a 道藏本《南華真經註疏》 卷 by 6-char window voting.

The 道藏 text interleaves 〔註〕〔疏〕 inside the 經文, so a long 白文 run is
never contiguous; short windows still land. Variant glyphs are folded first.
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
    '爲': '为', '為': '为', '无': '无', '無': '无', '眞': '真', '真': '真',
    '鯤': '鲲', '鲲': '鲲', '於': '于', '于': '于', '旣': '既', '既': '既',
    '著': '着', '着': '着', '衆': '众', '眾': '众', '敎': '教', '教': '教',
    '內': '内', '内': '内', '說': '说', '説': '说', '德': '德', '徳': '德',
    '虛': '虚', '虚': '虚', '氣': '气', '气': '气', '閒': '闲', '閑': '闲',
    '間': '间', '间': '间', '處': '处', '处': '处', '萬': '万', '万': '万',
    '與': '与', '与': '与', '體': '体', '体': '体', '聖': '圣', '圣': '圣',
    '從': '从', '从': '从', '辭': '辞', '辞': '辞', '實': '实', '实': '实',
}

PUNCT = re.compile(r'[〔〕\[\]（）()「」『』《》〈〉、，。；：？！,.;:?!\s—－\-·．「」“”‘’…]')


def norm(s):
    s = PUNCT.sub('', s)
    return ''.join(FOLD.get(c, c) for c in s)


vols = {}
for n in range(1, 36):
    vols[n] = norm(io.open(os.path.join(SRC, 'nanzhua_zhushu_%02d.txt' % n),
                           encoding='utf-8').read())

# 篇 -> 卷 range, from the 卷 headings of the 道藏 surrogate
PIAN = {
    'zz_01_xiaoyao': ('逍遙遊', [1]),
    'zz_02_qiwu': ('齊物論', [2, 3]),
    'zz_03_yangsheng': ('養生主', [4]),
    'zz_04_renjianshi': ('人間世', [5]),
    'zz_05_dechongfu': ('德充符', [6]),
    'zz_06_dazongshi': ('大宗師', [7, 8]),
    'zz_07_yingdiwang': ('應帝王', [9]),
    'zz_08_pianmu': ('駢拇', [10]),
    'zz_09_mati': ('馬蹄', [11]),
    'zz_10_quqie': ('胠篋', [12]),
    'zz_11_zaiyou': ('在宥', [13]),
    'zz_12_tiandi': ('天地', [14]),
    'zz_13_tiandao': ('天道', [15]),
    'zz_14_tianyun': ('天運', [16]),
    'zz_15_keyi': ('刻意', [17]),
    'zz_16_shanxing': ('繕性', [18]),
    'zz_17_qiushui': ('秋水', [19]),
    'zz_18_zhile': ('至樂', [20]),
    'zz_19_dasheng': ('達生', [21]),
    'zz_20_shanmu': ('山木', [22]),
    'zz_21_tianzifang': ('田子方', [23]),
    'zz_22_zhibeiyou': ('知北遊', [24]),
    'zz_23_gengsangchu': ('庚桑楚', [25]),
    'zz_24_xuwugui': ('徐無鬼', [26]),
    'zz_25_zeyang': ('則陽', [27]),
    'zz_26_waiwu': ('外物', [28]),
    'zz_27_yuyan': ('寓言', [29]),
    'zz_28_rangwang': ('讓王', [30]),
    'zz_29_daozhi': ('盜跖', [31]),
    'zz_30_shuojian': ('說劍', [32]),
    'zz_31_yufu': ('漁父', [33]),
    'zz_32_lieyukou': ('列禦寇', [34]),
    'zz_33_tianxia': ('天下', [35]),
}

quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
report = []
for q in quotes:
    key = q['key']
    nq = norm(q['quote'])
    if key in PIAN:
        pian, cand = PIAN[key]
        score = {}
        for n in cand:
            txt = vols[n]
            s = sum(1 for i in range(0, max(0, len(nq) - 6), 3)
                    if nq[i:i + 6] in txt)
            score[n] = s
        best = max(score, key=score.get)
        if len(cand) == 1:
            vol, conf = cand[0], 'single'
        elif score[best] and score[best] > min(score.values()):
            vol, conf = best, 'window(%d/%d)' % (score[best], sum(score.values()))
        else:
            vol, conf = None, 'ambiguous %s' % score
        report.append({'id': q['id'], 'key': key, 'pian': pian, 'vol': vol,
                       'conf': conf, 'score': score})
    else:
        # 注疏/序跋/他书：全文窗口投票，取命中最多的卷
        score = {n: sum(1 for i in range(0, max(0, len(nq) - 6), 3)
                        if nq[i:i + 6] in vols[n]) for n in vols}
        best = max(score, key=score.get)
        report.append({'id': q['id'], 'key': key, 'pian': '', 'vol': best
                       if score[best] else None,
                       'conf': 'raw-window(%d)' % score[best], 'score': {}})

json.dump(report, open(os.path.join(HERE, 'vol_report.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=0)

bad = [r for r in report if r['vol'] is None]
print('assigned %d / %d ; unassigned %d' % (len(report) - len(bad), len(report), len(bad)))
for r in bad:
    print('  ?? %-6s %-22s %s' % (r['id'], r['key'], r['conf']))
