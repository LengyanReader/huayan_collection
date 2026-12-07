# -*- coding: utf-8 -*-
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
for k in ['hanyu_duxun', 'sushi_xunqinglun', 'bianxunzi', 'du_xunzi_shuhou']:
    t = open(os.path.join('sources', k + '.txt'), encoding='utf-8').read()
    print('=====', k, len(t))
    print(t.replace('\n', ' | ')[:1200])
    print()
