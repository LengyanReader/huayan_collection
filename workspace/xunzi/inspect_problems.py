# -*- coding: utf-8 -*-
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')
PAIRS = [
    ('siku_091', '荀子'),
    ('xz_23_lilun', '本始材朴'),
    ('xz_06_feishierzi', '假今之世'),
    ('yantielun_04', '方李斯之相秦'),
    ('xz_01_quanxue', '形乎動靜'),
    ('xz_18_tianlun', '星隊木鳴'),
    ('xz_18_tianlun', '天職既立'),
    ('xz_21_jiebi', '槃水'),
    ('xz_23_lilun', '三年之喪'),
    ('xz_20_yuelun', '墨子非之'),
    ('xz_16_yibing', '齊之技擊'),
    ('xz_06_feishierzi', '舜禹之制'),
    ('xz_30_yaowen', '堯問於舜'),
    ('zhuzi_yulei_137', '荀卿'),
    ('xz_01_quanxue', '入乎耳'),
]
for k, n in PAIRS:
    t = open(os.path.join(SRC, k + '.txt'), encoding='utf-8').read()
    i = t.find(n)
    print('===', k, n, i)
    if i >= 0:
        print(t[max(0, i - 80):i + 380].replace('\n', '⏎'))
    else:
        # try shorter
        for m in (n[:3], n[-3:]):
            j = t.find(m)
            if j >= 0:
                print('  near', m, ':', t[max(0, j - 100):j + 300].replace('\n', '⏎'))
                break
