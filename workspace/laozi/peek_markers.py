# -*- coding: utf-8 -*-
"""Print context for candidate quote markers."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')

WANT = [
    ('jiutangshu_xuanzong', ['玄元皇帝', '崇玄', '道德經']),
    ('jiutangshu_liyi_4', ['玄元', '崇玄', '道德經']),
    ('xintangshu_xuanju', ['崇玄', '道德']),
    ('tanghuiyao_50', ['玄元皇帝', '道德經', '崇玄']),
    ('songshi_zhenzong', ['太上老君', '混元', '道君']),
    ('songshi_lizhi_8', ['太上老君', '混元', '道德']),
    ('mingshi_lizhi_4', ['老子', '太上']),
    ('ming_taizu_zhu', ['序', '朕', '道者']),
    ('hanshan_shang', ['序', '老氏', '虛無']),
    ('jiaohong_1', ['序', '老氏', '道']),
    ('wangfuzhi_yan', ['序', '老氏', '天下']),
    ('yuanshi_shilao', ['全真', '重陽', '丘處機']),
    ('weishu_shilao', ['太上老君', '寇謙之', '授']),
    ('houhanshu_xiangkai', ['老子', '浮屠', '夷狄']),
    ('shiji_taishigong', ['道家', '使人精神專一']),
    ('hanshu_yiwenzhi', ['道家者流', '老子鄰氏']),
    ('suishu_jingjizhi_3', ['老子道德經', '河上公', '王弼']),
    ('zhuangzi_tianxia', ['老聃', '關尹', '博大真人']),
    ('hanfei_jielao', ['道者', '德者', '理者']),
    ('hanfei_yulao', ['天下有道', '有形']),
    ('huainanzi_daoying', ['太清', '無窮', '道']),
    ('liji_zengziwen', ['老聃', '吾聞諸']),
    ('zhuzi_yulei_125', ['老子', '老氏', '楊朱']),
    ('qingjingjing', ['大道無形', '太上老君']),
    ('ganyingpian', ['太上曰', '禍福無門']),
    ('laoziming', ['好道', '世之', '老子']),
    ('shenxianzhuan_1', ['老子', '其母', '聃']),
    ('liexianzhuan_shang', ['老子', '李耳']),
    ('youlongzhuan', ['老氏', '姓李', '序']),
    ('taishang_hunyuan', ['老君', '混元', '出生']),
]


def show(key, kws):
    p = os.path.join(SRC, key + '.txt')
    t = open(p, encoding='utf-8').read()
    print('==========', key, len(t))
    for kw in kws:
        idx = 0
        n = 0
        while n < 2:
            i = t.find(kw, idx)
            if i < 0:
                break
            print('--- [%s] @%d' % (kw, i))
            print(t[max(0, i - 120):i + 200].replace('\n', ' ⏎ '))
            idx = i + len(kw)
            n += 1
        if n == 0:
            print('--- [%s] NOT FOUND' % kw)


for key, kws in WANT:
    show(key, kws)
