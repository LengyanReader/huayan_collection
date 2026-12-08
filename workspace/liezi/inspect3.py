# -*- coding: utf-8 -*-
"""Check Siku Liezi提要, skqs volume heads, and copy Zhuangzi chapters."""
import os
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
ZZ = os.path.join(HERE, '..', 'zhuangzi', 'sources')

t = open(os.path.join(SRC, 'siku_146.txt'), encoding='utf-8').read()
i = t.find('列子八卷')
print('列子八卷 @', i)
print(t[max(0, i - 120):i + 700].replace('\n', ' / '))

for k in ('skqs_01', 'skqs_02'):
    s = open(os.path.join(SRC, k + '.txt'), encoding='utf-8').read()
    print('\n=====', k, len(s))
    print(s[:500].replace('\n', ' / '))

COPY = {
    'zz_01_xiaoyao': '莊子·逍遙遊（自 workspace/zhuangzi 快照轉存）',
    'zz_07_yingdiwang': '莊子·應帝王（同上）',
    'zz_18_zhile': '莊子·至樂（同上）',
    'zz_19_dasheng': '莊子·達生（同上）',
    'zz_21_tianzifang': '莊子·田子方（同上）',
    'zz_28_rangwang': '莊子·讓王（同上）',
    'zz_32_lieyukou': '莊子·列禦寇（同上）',
    'zz_33_tianxia': '莊子·天下（同上）',
}
for k, label in COPY.items():
    src = os.path.join(ZZ, k + '.txt')
    dst = os.path.join(SRC, k + '.txt')
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copyfile(src, dst)
        print('copied', k, os.path.getsize(dst))
