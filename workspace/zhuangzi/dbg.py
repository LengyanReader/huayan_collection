# -*- coding: utf-8 -*-
import sys
import importlib.util

sys.stdout.reconfigure(encoding='utf-8')
spec = importlib.util.spec_from_file_location('mk', 'mkquotes.py')
mk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mk)

cases = {
    'q051': ('zz_17_qiushui', '不辯牛馬。'),
    'q059': ('zz_20_shanmu', '甘若醴。'),
    'q068': ('zz_32_lieyukou', '无能者无所求。'),
    'q060': ('zz_21_tianzifang', '日出而作，日入而息'),
    'q070': ('zz_33_tianxia', '寂漠无形，變化无常'),
    'q089': ('hanshu_030', '名周，宋人。'),
}
for qid, (k, needle) in cases.items():
    text = open('sources/%s.txt' % k, encoding='utf-8').read()
    i, je, mode = mk.locate(text, needle)
    print(qid, k, 'mode=%s' % mode, 'i=%d je=%d' % (i, je))
    if i >= 0:
        print('   text:', repr(text[max(0, i - 30):je + 30]))
    key = needle[:4]
    pos = text.find(key)
    print('   raw find %r at %d -> %r' % (key, pos, text[max(0, pos - 20):pos + 60] if pos >= 0 else ''))
