# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')

PROBES = [
    ('zz_01_xiaoyao', '鷦鷯'),
    ('zz_02_qiwu', '吹萬不同'),
    ('zz_02_qiwu', '朝三'),
    ('zz_03_yangsheng', '右師'),
    ('zz_04_renjianshi', '螳'),
    ('zz_05_dechongfu', '無情'),
    ('zz_06_dazongshi', '寥天'),
    ('zz_07_yingdiwang', '用心若鏡'),
    ('zz_09_mati', '伯樂'),
    ('zz_10_quqie', '聖人不死'),
    ('zz_11_zaiyou', '廣成子'),
    ('zz_12_tiandi', '玄珠'),
    ('zz_13_tiandao', '輪扁'),
    ('zz_17_qiushui', '濮水'),
    ('zz_18_zhile', '髑髏'),
    ('zz_19_dasheng', '承蜩'),
    ('zz_20_shanmu', '林回'),
    ('zz_21_tianzifang', '目擊'),
    ('zz_24_xuwugui', '匠石'),
    ('zz_25_zeyang', '蝸'),
    ('zz_26_waiwu', '鮒'),
    ('zz_28_rangwang', '原憲'),
    ('zz_30_shuojian', '天子之劍'),
    ('zz_33_tianxia', '惠施'),
    ('huainanzi_yaolue', '莊子'),
    ('hanshan_neipian_01', '逍遙'),
    ('chuanshan_jie', '莊子解'),
    ('songshi_021', '莊周'),
    ('zhuangzi_yi_quewu', '逍遙遊'),
]

for k, needle in PROBES:
    t = open('sources/%s.txt' % k, encoding='utf-8').read()
    i = t.find(needle)
    print('=== %s :: %s at %d' % (k, needle, i))
    if i >= 0:
        print(repr(t[max(0, i - 90):i + 150]))
