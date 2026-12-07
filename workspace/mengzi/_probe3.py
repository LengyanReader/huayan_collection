# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')


def ctx(k, pats, w=600):
    t = open('workspace/mengzi/sources/%s.txt' % k, encoding='utf-8').read()
    print('#' * 20, k)
    for p in pats:
        i = t.find(p)
        print('\n--', p, i)
        if i >= 0:
            print(repr(t[max(0, i - 80):i + w]))


ctx('mengzi_lianghuiwang_shang', ['卒然問曰'])
ctx('mengzi_lianghuiwang_xia', ['未聞弒君也'])
ctx('mengzi_lilou_xia', ['庶民去之'])
ctx('mengzi_lianghuiwang_shang', ['老吾老'])
ctx('mengzi_gaozi_xia', ['今之事君者'])
ctx('sishu_mengzi_xushuo', ['字子車', '親受業於子思'])
