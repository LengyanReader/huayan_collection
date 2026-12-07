# -*- coding: utf-8 -*-
"""Correct the 荀子集解 volume titles in manifest.json (楊倞 twenty-volume order)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
MP = os.path.join(HERE, 'manifest.json')
m = json.load(open(MP, encoding='utf-8'))

TITLES = {
    'jj_01': '勸學、修身', 'jj_02': '不苟、榮辱',
    'jj_03': '非相、非十二子、仲尼', 'jj_04': '儒效',
    'jj_05': '王制', 'jj_06': '富國', 'jj_07': '王霸',
    'jj_08': '君道', 'jj_09': '臣道、致士', 'jj_10': '議兵',
    'jj_11': '彊國、天論', 'jj_12': '正論', 'jj_13': '禮論',
    'jj_14': '樂論', 'jj_15': '解蔽', 'jj_16': '正名',
    'jj_17': '性惡、君子', 'jj_18': '成相、賦',
    'jj_19': '大略', 'jj_20': '宥坐、子道、法行、哀公、堯問',
}
for key, pian in TITLES.items():
    item = m[key]
    n = int(key.split('_')[1])
    digit = '〇一二三四五六七八九'
    if n < 10:
        cn = digit[n]
    elif n == 10:
        cn = '十'
    elif n < 20:
        cn = '十' + digit[n % 10]
    else:
        cn = '二十'
    item['edition'] = '清光緒十七年刻本《荀子集解》卷%s（%s）' % (cn, pian)
    if key == 'jj_01':
        item['edition_note'] = ('影本：IA 02091526.cn（清光緒十七年刻本，北大藏 CADAL 掃描）'
                                '卷首頁10–57；維基文庫 Page 轉錄即據此冊。')
    else:
        item['edition_note'] = ('影本在 IA 02091525.cn–02091534.cn 十冊內；'
                                '冊次葉序待核〔待核〕。')
json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('patched', len(TITLES), 'volumes')
for k in sorted(TITLES):
    print(k, m[k]['edition'])
