# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')


def ctx(k, pats, w=500):
    t = open('workspace/mengzi/sources/%s.txt' % k, encoding='utf-8').read()
    print('#' * 20, k)
    for p in pats:
        i = t.find(p)
        print('\n--', p, i)
        if i >= 0:
            print(t[max(0, i - 120):i + w].replace('\n', ' '))


ctx('mengzi_wanchang_shang', ['說詩', '以意逆志', '不以文害辭'])
ctx('mengzi_gaozi_xia', ['什一', '關市', '來年'])
ctx('mengzi_tengwengong_xia', ['後車', '數十乘', '泰'])
