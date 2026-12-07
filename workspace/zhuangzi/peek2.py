# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
for f in ['zhuangzi_yi_siku', 'zhuangzi_jiegu', 'zhuangzi_zhangyi_xu', 'nanhua_kouyi',
          'zhuangzi_kouyi_01', 'hanshan_neipian_01', 'zhuangzi_yi_quewu', 'songshi_022',
          'zhuzi_yulei_125', 'shishuo_wenxue', 'xunzi_jiebi', 'huainanzi_yaolue',
          'chuanshan_jie']:
    t = open('sources/%s.txt' % f, encoding='utf-8').read()
    print('=' * 18, f, len(t))
    print(t[:360].replace('\n', ' / '))
    print('...')
    print(t[-200:].replace('\n', ' / '))
    print()
