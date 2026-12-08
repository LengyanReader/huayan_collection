# -*- coding: utf-8 -*-
"""Print key passages from the fetched Liezi sources."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')


def show(key, needles, width=260):
    p = os.path.join(SRC, key + '.txt')
    if not os.path.exists(p):
        print('MISSING', key)
        return
    t = open(p, encoding='utf-8').read()
    print('=====', key, len(t))
    for n in needles:
        i = t.find(n)
        print('--', n, '@', i)
        if i >= 0:
            print(t[max(0, i - 80):i + width].replace('\n', ' / '))


show('jishi_fu2', ['劉向', '張湛', '列子序', '湛聞之先父'])
show('bian_liezi', ['列子'], 400)
show('zuilu_liezi', ['列子'], 300)
show('tianbao_zou', ['列子'], 200)
show('tanghuiyao_050', ['列子', '沖虛'], 260)
show('songshi_007', ['列子', '至德'], 260)
show('shijia_18', ['列子'], 400)
show('gujinweishu', ['列子'], 300)
