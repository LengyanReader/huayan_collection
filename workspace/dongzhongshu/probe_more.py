# -*- coding: utf-8 -*-
"""Probe remaining candidate titles (論衡, 總目, 文獻通考, 崇文總目)."""
import sys

from ws import pages, session

sys.stdout.reconfigure(encoding='utf-8')

TITLES = [
    '論衡/本性', '論衡/案書', '論衡/卷三', '論衡/03', '論衡/卷29',
    '論衡/對作', '論衡/佚文',
    '朱子語類/137', '朱子語類/卷一三七',
    '欽定四庫全書總目 (四庫全書本)/卷29', '欽定四庫全書總目 (四庫全書本)/卷029',
    '四庫全書總目提要/卷29', '四庫全書總目提要/卷二十九',
    '文獻通考/卷183', '文獻通考/卷一百八十三',
    '崇文總目/卷一', '崇文總目/卷01',
    '郡齋讀書志/卷1', '郡齋讀書志/卷一上',
    '直齋書錄解題/卷三',
    '漢書/卷027', '漢書/卷024', '漢書/卷088', '漢書/卷022',
    '春秋繁露 (四庫全書本)/目録',
    '春秋繁露 (四部叢刊本)/序', '春秋繁露 (四部叢刊本)/目録',
]

sess = session()
for i in range(0, len(TITLES), 15):
    for p in pages(sess, TITLES[i:i + 15]):
        print(('MISS ' if p.get('missing') else 'OK   ')
              + '%-46s %s' % (p['title'], p.get('length')))
