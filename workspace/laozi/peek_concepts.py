# -*- coding: utf-8 -*-
"""Dump context windows around key markers into a UTF-8 report."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

WANT = [
    ('hanshu_yiwenzhi', ['道家者流']),
    ('suishu_jingjizhi_3', ['老子道德經']),
    ('jiutangshu_liyi_4', ['玄元皇帝', '崇玄']),
    ('jiutangshu_xuanzong', ['崇玄', '玄元皇帝']),
    ('tanghuiyao_50', ['玄元', '崇玄']),
    ('xintangshu_xuanju', ['崇玄']),
    ('songshi_zhenzong', ['太上老君', '混元']),
    ('songshi_lizhi_8', ['太上老君', '混元']),
    ('mingshi_lizhi_4', ['老子']),
    ('weishu_shilao', ['太上老君', '寇謙之']),
    ('houhanshu_xiangkai', ['老子', '浮屠']),
    ('yuanshi_shilao', ['全真', '重陽', '丘處機']),
    ('hanyu_yuandao', ['老子']),
    ('zhuzi_yulei_125', ['老子']),
    ('zhuangzi_tianxia', ['老聃']),
    ('hanfei_jielao', ['道者', '德者', '理者']),
    ('huainanzi_daoying', ['太清', '道']),
    ('liji_zengziwen', ['老聃']),
    ('shiji_taishigong', ['道家']),
    ('ming_taizu_zhu', ['序', '朕']),
    ('tang_xuanzong_zhu', ['序']),
    ('wangfuzhi_yan', ['序', '老氏']),
    ('jiaohong_1', ['序']),
    ('hanshan_shang', ['序']),
    ('qingjingjing', ['大道無形']),
    ('ganyingpian', ['太上曰']),
    ('youlongzhuan', ['姓李', '老氏']),
    ('taishang_hunyuan', ['老君']),
]

out = []
for key, kws in WANT:
    t = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
    out.append('========== %s (%d chars)' % (key, len(t)))
    for kw in kws:
        i = t.find(kw)
        if i < 0:
            out.append('--- [%s] NOT FOUND' % kw)
            continue
        out.append('--- [%s] @%d' % (kw, i))
        out.append(t[max(0, i - 160):i + 420].replace('\n', ' ⏎ '))
open(os.path.join(HERE, '_peek2.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('wrote', sum(len(x) for x in out))
