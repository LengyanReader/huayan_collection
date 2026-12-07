# -*- coding: utf-8 -*-
"""Report whether candidate anchors exist in the Xunzi snapshots."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')

PAIRS = [
    ('xz_01_quanxue', '學不可以已'),
    ('xz_01_quanxue', '君子生非異也'),
    ('xz_01_quanxue', '積善成德'),
    ('xz_01_quanxue', '鍥而不舍'),
    ('xz_01_quanxue', '君子結於一也'),
    ('xz_02_xiushen', '見善，修然必以自存也'),
    ('xz_02_xiushen', '君子役物，小人役於物'),
    ('xz_03_bugou', '君子行不貴苟難'),
    ('xz_04_rongru', '材性知能，君子小人一也'),
    ('xz_05_feixiang', '相人，古之人無有也'),
    ('xz_06_feishierzi', '假今之世'),
    ('xz_06_feishierzi', '略法先王而不知其統'),
    ('xz_07_zhongni', '仲尼之門，五尺之豎子'),
    ('xz_09_ruxiao', '大儒之效'),
    ('xz_10_wangzhi', '水火有氣而無生'),
    ('xz_10_wangzhi', '君者，舟也'),
    ('xz_11_fuguo', '足國之道'),
    ('xz_12_wangba', '國者，天下之制利用也'),
    ('xz_13_jundao', '有亂君，無亂國'),
    ('xz_14_chendao', '從命而利君謂之順'),
    ('xz_15_zhishi', '刑政平而百姓歸之'),
    ('xz_16_yibing', '凡在大王，將率末事也'),
    ('xz_16_yibing', '齊之技擊'),
    ('xz_17_qiangguo', '力術止，義術行'),
    ('xz_18_tianlun', '天行有常'),
    ('xz_18_tianlun', '大天而思之'),
    ('xz_18_tianlun', '制天命而用之'),
    ('xz_18_tianlun', '星隊木鳴'),
    ('xz_19_zhenglun', '世俗之為說者曰'),
    ('xz_20_yuelun', '夫樂者，樂也'),
    ('xz_20_yuelun', '樂合同，禮別異'),
    ('xz_21_jiebi', '凡人之患，蔽於一曲'),
    ('xz_21_jiebi', '虛壹而靜'),
    ('xz_21_jiebi', '人心譬如槃水'),
    ('xz_21_jiebi', '道者，古今之正權'),
    ('xz_22_zhengming', '名定而實辨'),
    ('xz_22_zhengming', '約定俗成'),
    ('xz_23_lilun', '禮起於何也'),
    ('xz_23_lilun', '人生而有欲'),
    ('xz_23_lilun', '三年之喪'),
    ('xz_24_yousuo', '孔子觀於魯桓公之廟'),
    ('xz_25_zidao', '入孝出弟'),
    ('xz_26_xinge', '人之性惡'),
    ('xz_26_xinge', '塗之人可以為禹'),
    ('xz_26_xinge', '化性而起僞'),
    ('xz_27_faxing', '君子有三恕'),
    ('xz_28_aigong', '魯哀公問於孔子曰'),
    ('xz_29_dalue', '君人者，隆禮尊賢而王'),
    ('xz_30_yaowen', '堯問於舜曰'),
    ('xz_31_junzi', '天子無妻'),
    ('xz_32_fu', '爰有大物'),
    ('xz_08_chengxiang', '請成相'),
    ('xz_yangxu', '孟軻闡其前'),
    ('liuxiang_xulu', '所校讎中'),
    ('shiji_074', '荀卿，趙人'),
    ('shiji_074', '李斯嘗為弟子'),
    ('shiji_087', '李斯者，楚上蔡人也'),
    ('hanshu_030', '孫卿子'),
    ('zhanguoce_chu4', '孫子天下之賢人'),
    ('yantielun_04', '荀卿'),
    ('zhuzi_yulei_137', '荀子'),
    ('siku_091', '荀子'),
    ('hanyu_duxun', '荀'),
    ('sushi_xunqinglun', '荀卿'),
    ('bianxunzi', '荀'),
    ('du_xunzi_shuhou', '荀'),
    ('shuxue', '荀卿之學出於孔氏'),
    ('jj_00_xu', '性惡之說非荀子本意也'),
    ('jj_00_xu', '荀子論學論治皆以禮爲宗'),
    ('jj_00_lilue', '宋台州本'),
    ('jj_00_lilue', '影鈔大字宋本'),
    ('jj_00_kaozheng2', '荀卿'),
    ('jj_01', '君子曰學不可以已'),
    ('jj_18', '人之性惡其善者僞也'),
]

for key, needle in PAIRS:
    p = os.path.join(SRC, key + '.txt')
    if not os.path.isfile(p):
        print('MISSING FILE', key)
        continue
    t = open(p, encoding='utf-8').read()
    i = t.find(needle)
    print('%-18s %-28s %s' % (key, needle, ('OK @%d' % i) if i >= 0 else 'NOT FOUND'))
