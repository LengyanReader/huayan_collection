# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')
for k, kw in [('youlongzhuan', '夢太陽'), ('wangfuzhi_yan', '其誣久矣'),
              ('laozi_xianger', '一散形'), ('liexianzhuan_shang', '積八十')]:
    p = 'workspace/laozi/sources/' + k + '.txt'
    try:
        t = open(p, encoding='utf-8').read()
    except Exception as e:
        print(k, e)
        continue
    i = t.find(kw)
    print('##', k, i)
    print(t[max(0, i - 150):i + 320])
    print()
