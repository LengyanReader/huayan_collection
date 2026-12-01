# -*- coding: utf-8 -*-
"""Check candidate quotations against fetched sources; print OK/FAIL + context."""
import sys
import os
import re

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

C = [
    # 論語
    ('lunyu_01', '學而時習之，不亦說乎'),
    ('lunyu_02', '吾十有五而志于學'),
    ('lunyu_02', '道之以政，齊之以刑，民免而無恥'),
    ('lunyu_02', '學而不思則罔，思而不學則殆'),
    ('lunyu_04', '吾道一以貫之'),
    ('lunyu_04', '君子喻於義，小人喻於利'),
    ('lunyu_04', '朝聞道，夕死可矣'),
    ('lunyu_06', '質勝文則野，文勝質則史'),
    ('lunyu_06', '敬鬼神而遠之'),
    ('lunyu_06', '中庸之爲德也'),
    ('lunyu_07', '志於道，據於德，依於仁，游於藝'),
    ('lunyu_11', '未知生，焉知死'),
    ('lunyu_12', '克己復禮爲仁'),
    ('lunyu_12', '君君，臣臣，父父，子子'),
    ('lunyu_13', '名不正則言不順'),
    ('lunyu_13', '君子和而不同，小人同而不和'),
    ('lunyu_15', '有教無類'),
    ('lunyu_15', '人能弘道，非道弘人'),
    ('lunyu_16', '不患寡而患不均'),
    ('lunyu_17', '性相近也，習相遠也'),
    # 孟子
    ('mengzi_gaozi_shang', '人性之善也，猶水之就下也'),
    ('mengzi_gaozi_shang', '惻隱之心，人皆有之'),
    ('mengzi_jinxin_xia', '民爲貴，社稷次之，君爲輕'),
    ('mengzi_jinxin_shang', '盡其心者，知其性也'),
    ('mengzi_tengwengong_shang', '勞心者治人，勞力者治於人'),
    ('mengzi_tengwengong_shang', '有恆產者有恆心'),
    ('mengzi_jinxin_shang', '得天下英才而教育之'),
    # 荀子
    ('xunzi_xinge', '人之性惡，其善者僞也'),
    ('xunzi_tianlun', '天行有常，不爲堯存，不爲桀亡'),
    ('xunzi_quanxue', '學不可以已'),
    ('xunzi_quanxue', '青，取之於藍，而青於藍'),
    ('xunzi_lilun', '禮者，養也'),
    ('xunzi_feishierzi', '略法先王而不知其統'),
    # 大學中庸
    ('liji_daxue', '大學之道，在明明德，在親民，在止於至善'),
    ('liji_daxue', '物格而后知至'),
    ('liji_daxue', '自天子以至於庶人，壹是皆以修身爲本'),
    ('liji_zhongyong', '天命之謂性，率性之謂道，修道之謂教'),
    ('liji_zhongyong', '博學之，審問之，慎思之，明辨之，篤行之'),
    ('liji_zhongyong', '中也者，天下之大本也'),
    # 禮記
    ('liji_liyun', '大道之行也，天下爲公'),
    ('liji_quli_shang', '禮尚往來'),
    ('liji_xueji', '玉不琢，不成器'),
    ('liji_yueji', '樂者，天地之和也'),
    # 易
    ('yijing_qian', '天行健，君子以自強不息'),
    ('yizhuan_xici_shang', '一陰一陽之謂道'),
    ('yizhuan_xici_shang', '形而上者謂之道，形而下者謂之器'),
    ('yizhuan_xici_xia', '窮則變，變則通，通則久'),
    # 尚書 詩經
    ('shangshu_yaodian', '克明俊德，以親九族'),
    ('shijing_guanju', '關關雎鳩，在河之洲'),
    ('shijing_guanju', '詩者，志之所之也'),
    # 左傳 公羊
    ('zuozhuan_zhao', '禮，天之經也'),
    ('gongyang_yin', '大一統也'),
    # 漢書 繁露
    ('hanshu_yiwenzhi', '儒家者流，蓋出於司徒之官'),
    ('hanshu_yiwenzhi', '諸子十家，其可觀者九家而已'),
    ('hanshu_dongzhongshu', '道之大原出於天'),
    ('chunqiufanlu_11', '王道之三綱，可求於天'),
    ('chunqiufanlu_11', '天亦人之曾祖父也'),
    ('chunqiufanlu_10', '名號之正'),
    # 韓愈 周張
    ('yuandao', '博愛之謂仁'),
    ('yuandao', '堯以是傳之舜'),
    ('taijitushuo', '無極而太極'),
    ('tongshu', '誠者，聖人之本'),
    ('ximing', '民吾同胞，物吾與也'),
    ('jinsilu_02', '爲天地立心'),
    ('jinsilu_02', '涵養須用敬'),
    ('jinsilu_01', '性即理也'),
    # 朱陸王
    ('daxue_zhangju', '所謂致知在格物者'),
    ('xiangshan_02', '心即理'),
    ('chuanxilu_shang', '心即理也'),
    ('chuanxilu_shang', '知是行之始，行是知之成'),
    ('chuanxilu_zhong', '致良知'),
    ('chuanxilu_xia', '滿街都是聖人'),
    ('chuanxilu_xia', '無善無惡心之體'),
    # 明清
    ('mingyi', '天下爲主，君爲客'),
    ('mingyi', '天下之大害者，君而已矣'),
    ('rizhilu_13', '匹夫之賤與有責焉'),
    ('mengzi_ziyi', '以理殺人'),
    ('mengzi_ziyi', '理者，存乎欲者也'),
    ('wenshi_tongyi', '六經皆史也'),
]


def norm(s):
    return re.sub(r'\s+', '', s)


def main():
    cache = {}
    ok = fail = 0
    for key, frag in C:
        if key not in cache:
            p = os.path.join(SRC, key + '.txt')
            cache[key] = norm(open(p, encoding='utf-8').read()) if os.path.exists(p) else ''
        n = cache[key]
        f = norm(frag)
        i = n.find(f)
        if i >= 0:
            ok += 1
            print('OK   [%s] %s' % (key, frag))
        else:
            fail += 1
            print('FAIL [%s] %s' % (key, frag))
            # show best partial: first 6 chars
            j = n.find(f[:6])
            if j >= 0:
                print('      ctx: %s' % n[max(0, j - 20): j + 80])
    print('\nok=%d fail=%d' % (ok, fail))


if __name__ == '__main__':
    main()
