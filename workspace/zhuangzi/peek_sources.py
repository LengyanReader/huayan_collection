# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
files = ['zz_01_xiaoyao', 'nanzhua_zhushu_01', 'shiji_063', 'guoxiang_xu',
         'chengxuanying_xu', 'tanghuiyao_050', 'songshi_021', 'lisshi_zhenxian_6',
         'chuanshan_tong', 'chuanshan_jie', 'nanzhua_zhushu_toc']
for f in files:
    t = open('sources/%s.txt' % f, encoding='utf-8').read()
    print('=' * 20, f, len(t))
    print(t[:700].replace('\n', ' / '))
    print()
