# -*- coding: utf-8 -*-
"""Kongzi work-space snapshot audit.

Checks that every manifest entry has a non-trivial plain-text snapshot and
that each snapshot actually contains the markers the article relies on.
Records SHA-256 of the cleaned text so later quotes can be traced back.

Usage: python check_snapshots.py [--prune]
  --prune   drop manifest entries / files whose cleaned text is < 400 chars
"""
import glob
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
MPATH = os.path.join(HERE, 'manifest.json')

MARKERS = {
    'shiji_kongzi_shijia_dj': ['孔子', '魯'],
    'shiji_zhongni_dizi_dj': ['顏回', '子路'],
    'shiji_ru_lin_dj': ['儒'],
    'zuozhuan_ding': ['孔子'],
    'zuozhuan_ai': ['孔子'],
    'guoyu_luyu_xia': ['孔子'],
    'liji_tangong_shang': ['孔子'],
    'liji_tangong_xia': ['孔子'],
    'kongzi_jiayu_01': ['孔子'],
    'suishu_jingjizhi_1': ['論語'],
    'lunyu_zhushu_01': ['學而'],
    'lunyu_zhushu_01_c': ['論語'],
    'hanshu_yiwenzhi': ['論語'],
    'jiutangshu_liyi': ['孔子'],
    'songshi_lizhi': ['孔子'],
    'mengzi_tengwengong_xia': ['孔子'],
    'chunqiu_ai': ['獲麟'],
}


def main():
    prune = '--prune' in sys.argv
    m = json.load(open(MPATH, encoding='utf-8'))
    if prune:
        dropped = [k for k, v in m.items() if v.get('chars', 0) < 400]
        for k in dropped:
            for f in glob.glob(os.path.join(SRC, k + '.*.txt')):
                os.remove(f)
            m.pop(k)
        json.dump(m, open(MPATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('pruned:', dropped)

    bad = []
    total = 0
    for k in sorted(m):
        p = os.path.join(SRC, k + '.txt')
        if not os.path.exists(p):
            bad.append((k, 'missing file'))
            continue
        raw = open(p, 'rb').read()
        t = raw.decode('utf-8')
        h = hashlib.sha256(raw).hexdigest()
        total += len(t)
        miss = [x for x in MARKERS.get(k, []) if x not in t]
        m[k]['sha256'] = h
        status = 'OK' if not miss and len(t) >= 400 else 'CHECK'
        if status != 'OK':
            bad.append((k, 'len=%d miss=%s' % (len(t), miss)))
        print('%-28s %7d  %s  %s' % (k, len(t), h[:16], status))
    json.dump(m, open(MPATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('--- %d keys, %d chars total' % (len(m), total))
    if bad:
        print('ISSUES:')
        for k, why in bad:
            print('  %-28s %s' % (k, why))
        sys.exit(1)
    print('ALL SNAPSHOTS OK')


if __name__ == '__main__':
    main()
