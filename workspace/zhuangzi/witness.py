# -*- coding: utf-8 -*-
"""Build witness.yaml (per-source edition / facsimile / reliability grade) and
stamp every quote with its witness, volume and grade.

Tier definitions (single scale, used throughout the article):
  A  影本親核  — the quoted words were read off a photographic reproduction;
                edition, volume and page are recorded.
  B  定本錄文  — the transcription names a definite edition (Zhengtong Daozang,
                Siku, a Qing imprint, a punctuated critical edition) and the
                passage was checked against that edition's text system.
  C  通行錄文  — a digital transcription whose exemplar is only broadly
                indicated; usable as an index, not as a final citation.
  D  轉引      — quoted at second hand, from a catalogue notice or another work.
"""
import io
import json
import os
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

IA = 'https://archive.org/details/'

# key -> (grade, edition, facsimile ids, note)
SPEC = {
    'nanzhua_zhushu_01': ('B', '正統道藏本《南華真經註疏》卷一（郭象註・成玄英疏）',
                          ['02092062.cn'],
                          '影本卷一卷首（題「南華真經注疏卷之一・內篇逍遙遊第一」，經文大字、郭象註雙行、成玄英疏低一格）已見：IA 02092062.cn 頁12；該條注文未逐字回核，故不列 A。'),
    'nanzhua_zhushu_19': ('B', '正統道藏本《南華真經註疏》卷十九（郭象註・成玄英疏）',
                          [],
                          '影本在 IA 02092062.cn–02092083.cn 二十二冊內；冊十始卷十四（已核），卷十九所在冊次待核〔待核〕。'),
    'nanzhua_zhushu_35': ('B', '正統道藏本《南華真經註疏》卷三十五（郭象註・成玄英疏）',
                          [],
                          '影本在 IA 二十二冊內；末冊 02092083.cn 始卷三十四（頁1 已核），卷三十五當在該冊後半，頁序待核〔待核〕。'),
    'chengxuanying_xu': ('A', '正統道藏本《南華真經註疏》卷首〈南華真經疏序〉',
                         ['02092062.cn'],
                         '疏序已親核：IA 02092062.cn 頁3（序首）、頁5–6（三釋、支遁義）。影本作「玄感不疾而速」，錄文作「元感」，本文兩存。'),
    'zhuangzi_yi_siku': ('B', '明焦竑《莊子翼》卷首，欽定四庫全書本',
                         ['06048979.cn'], '四庫本影印存（莊子翼卷一），未逐葉親核。'),
    'zhuangzi_yi_quewu': ('B', '陳景元《莊子闕誤》，附《莊子翼》卷末，四庫全書本',
                          ['06048979.cn'], '四庫本影印存，未逐葉親核。'),
    'zhuangzi_kouyi_01': ('B', '宋林希逸《莊子口義》卷一，欽定四庫全書本',
                          ['06048970.cn'], '四庫本影印存，未逐葉親核。'),
    'zhuangzi_jiegu': ('C', '章炳麟《莊子解故》序，民國排印本', [],
                       '未見早期影本；錄文底本為民國排印本〔待核〕。'),
    'wangkaiyun_xu': ('C', '王闓運《莊子注敘》，《湘綺樓文集》卷三，清末刻本', [],
                      '未見影本；錄文底本待核。'),
    'zhuangzi_zhangyi_xu': ('C', '《莊子章義》序', [],
                            '撰者未署，錄文出處待核。'),
    'chuanshan_tong': ('C', '王夫之《莊子通敘》，《船山遺書》本', [],
                       '未見影本；錄文底本為船山遺書排印本。'),
    'chuanshan_jie': ('C', '王夫之《莊子解》序跋，《船山遺書》本', [],
                      '未見影本；錄文底本為船山遺書排印本。'),
    'hanshan_neipian_01': ('C', '明憨山德清《莊子內篇註》卷一', [],
                           '代本為簡體錄文，照錄不轉寫；影本未得。'),
    'shiji_063': ('B', '《史記》卷六十三〈老子韓非列傳〉，中華書局點校本', [],
                  '錄文底本為點校本；明正德刻本影印另存（IA nlc-892-cbm0473 諸冊），未逐葉對校。'),
    'hanshu_030': ('C', '《漢書》卷三十〈藝文志〉', [],
                   '通行錄文；明刻本影印存於 IA（nlc-892-cbm0502 等），未逐葉對校。'),
    'suishu_34': ('B', '《隋書》卷三十四〈經籍志〉，四庫全書本', [],
                  '四庫本錄文；元大德刻本影印另存（IA nlc-892-cbm0359），未逐葉對校。'),
    'xintangshu_059': ('C', '《新唐書》卷五十九〈藝文志〉', [],
                       '通行錄文；影本待核。'),
    'songshi_205': ('C', '《宋史》卷二〇五〈藝文志〉', [],
                    '通行錄文；清刻本影印存於 IA（06075476.cn 等），未逐葉對校。'),
    'songshi_021': ('C', '《宋史》卷二十一〈徽宗紀三〉', [], '通行錄文。'),
    'songshi_022': ('C', '《宋史》卷二十二〈徽宗紀四〉', [], '通行錄文。'),
    'tongzhi_067': ('B', '《通志》卷六十七〈藝文略〉，四庫全書本', [], '四庫本錄文。'),
    'tanghuiyao_050': ('C', '《唐會要》卷五十〈尊崇道教〉', [],
                       '通行錄文；清刻本影印存於 IA（nlc-892-cbm0527），未逐葉對校。'),
    'jiutangshu_009': ('C', '《舊唐書》卷九〈玄宗紀下〉', [], '通行錄文。'),
    'zhuzi_yulei_125': ('C', '《朱子語類》卷一二五', [],
                        '通行錄文；明刻本影印存於 IA（06049759.cn 等），未逐葉對校。'),
    'shishuo_wenxue': ('C', '《世說新語・文學》', [],
                       '通行錄文；明刻本影印存於 IA（06081641.cn 等），未逐葉對校。'),
    'xunzi_jiebi': ('C', '《荀子・解蔽》', [],
                    '通行錄文；影本待核。'),
    'huainanzi_yaolue': ('C', '《淮南子・要略》', [],
                         '通行錄文；明刻本影印存於 IA（nlc-892-cbm1568），未逐葉對校。'),
    'ruanji_daren': ('C', '阮籍《大人先生傳》', [], '通行錄文；影本待核。'),
    'lisshi_zhenxian_6': ('C', '元趙道一《歷世真仙體道通鑑》卷六，正統道藏本', [],
                          '道藏本錄文；影本在 IA 正統道藏全帙內，未定位到冊葉。'),
}

# 篇 -> 道藏 卷（以卷首標題為據）
PIAN_VOL = {
    'zz_01_xiaoyao': ('逍遙遊', 1), 'zz_02_qiwu': ('齊物論', 2),
    'zz_03_yangsheng': ('養生主', 4), 'zz_04_renjianshi': ('人間世', 5),
    'zz_05_dechongfu': ('德充符', 6), 'zz_06_dazongshi': ('大宗師', 7),
    'zz_07_yingdiwang': ('應帝王', 9), 'zz_08_pianmu': ('駢拇', 10),
    'zz_09_mati': ('馬蹄', 11), 'zz_10_quqie': ('胠篋', 12),
    'zz_11_zaiyou': ('在宥', 13), 'zz_12_tiandi': ('天地', 14),
    'zz_13_tiandao': ('天道', 15), 'zz_14_tianyun': ('天運', 16),
    'zz_15_keyi': ('刻意', 17), 'zz_16_shanxing': ('繕性', 18),
    'zz_17_qiushui': ('秋水', 19), 'zz_18_zhile': ('至樂', 20),
    'zz_19_dasheng': ('達生', 21), 'zz_20_shanmu': ('山木', 22),
    'zz_21_tianzifang': ('田子方', 23), 'zz_22_zhibeiyou': ('知北遊', 24),
    'zz_23_gengsangchu': ('庚桑楚', 25), 'zz_24_xuwugui': ('徐無鬼', 26),
    'zz_25_zeyang': ('則陽', 27), 'zz_26_waiwu': ('外物', 28),
    'zz_27_yuyan': ('寓言', 29), 'zz_28_rangwang': ('讓王', 30),
    'zz_29_daozhi': ('盜跖', 31), 'zz_30_shuojian': ('說劍', 32),
    'zz_31_yufu': ('漁父', 33), 'zz_32_lieyukou': ('列禦寇', 34),
    'zz_33_tianxia': ('天下', 35),
}

# 卷二–三、卷七–八 分屬兩卷者，逐條以分段比對定卷（locate_vol.py）
MULTI = {'zz_02_qiwu': {3: ['q017', 'q018', 'q019']},
         'zz_06_dazongshi': {8: ['q038', 'q108']}}

# 行內引註用的短式（長式見 witness.yaml 的 edition）
SHORT = {
    'shiji_063': '《史記》卷六十三',
    'hanshu_030': '《漢書》卷三十',
    'suishu_34': '《隋書》卷三十四（四庫本）',
    'xintangshu_059': '《新唐書》卷五十九',
    'songshi_205': '《宋史》卷二〇五',
    'songshi_021': '《宋史》卷二十一',
    'songshi_022': '《宋史》卷二十二',
    'tongzhi_067': '《通志》卷六十七（四庫本）',
    'tanghuiyao_050': '《唐會要》卷五十',
    'jiutangshu_009': '《舊唐書》卷九',
    'zhuzi_yulei_125': '《朱子語類》卷一二五',
    'shishuo_wenxue': '《世說新語・文學》',
    'xunzi_jiebi': '《荀子・解蔽》',
    'huainanzi_yaolue': '《淮南子・要略》',
    'ruanji_daren': '阮籍《大人先生傳》',
    'lisshi_zhenxian_6': '《歷世真仙體道通鑑》卷六',
    'zhuangzi_yi_siku': '《莊子翼》卷首（四庫本）',
    'zhuangzi_yi_quewu': '《莊子闕誤》（四庫本）',
    'zhuangzi_kouyi_01': '林希逸《莊子口義》卷一（四庫本）',
    'zhuangzi_jiegu': '章炳麟《莊子解故》序',
    'wangkaiyun_xu': '王闓運《莊子注敘》',
    'zhuangzi_zhangyi_xu': '《莊子章義》序',
    'chuanshan_tong': '王夫之《莊子通敘》',
    'chuanshan_jie': '王夫之《莊子解》序',
    'hanshan_neipian_01': '憨山《莊子內篇註》卷一',
}


def cn(n):
    """1..99 -> Chinese numeral used in 卷 headings (一, 二, …, 三十五)."""
    d = '〇一二三四五六七八九'
    if n < 10:
        return d[n]
    if n == 10:
        return '十'
    if n < 20:
        return '十' + d[n % 10]
    return d[n // 10] + '十' + (d[n % 10] if n % 10 else '')


def main():
    quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    seg = json.load(open(os.path.join(HERE, 'segcov.json'), encoding='utf-8'))
    used = {}
    for q in quotes:
        used.setdefault(q['key'], []).append(q['id'])

    wit = {'tiers': {
        'A': '影本親核：引文逐字讀自影本，記版本、卷、頁。',
        'B': '定本錄文：錄文所據為明確刻本或點校本，並經該版本系統比對。',
        'C': '通行錄文：數位錄文，底本僅大致可指，作索引而不作定讞。',
        'D': '轉引：由他書、目錄或前人論著述及，未見原篇。',
    }, 'sources': []}

    for key, ids in sorted(used.items()):
        if key in PIAN_VOL:
            pian, vol = PIAN_VOL[key]
            tot_n = sum(seg.get(i, {}).get('n', 0) for i in ids)
            tot_h = sum(seg.get(i, {}).get('hit', 0) for i in ids)
            rec = {
                'id': key, 'title': '《莊子・%s》' % pian,
                'edition': '維基文庫白文（底本未署）；道藏本《南華真經註疏》卷%s 經文' % cn(vol),
                'facsimile': (['02092062.cn'] if vol == 1 else []),
                'grade': 'B',
                'grade_note': ('代本底本未署；已按分段與道藏本卷%s 經文比對（%d/%d 段見）。'
                               '影本在 IA 02092062.cn–02092083.cn 二十二冊內，'
                               '冊次待核〔待核〕。' % (cn(vol), tot_h, tot_n)),
                'vol': vol, 'quotes': ids,
            }
        else:
            g, ed, fac, note = SPEC[key]
            rec = {'id': key, 'title': ed.split('，')[0], 'edition': ed,
                   'facsimile': fac, 'grade': g, 'grade_note': note,
                   'vol': None, 'quotes': ids}
        wit['sources'].append(rec)

    # 逐條 stamp
    for q in quotes:
        key = q['key']
        if key in PIAN_VOL:
            vol = PIAN_VOL[key][1]
            for v, qids in MULTI.get(key, {}).items():
                if q['id'] in qids:
                    vol = v
            q['vol'] = vol
            q['grade'] = 'B'
            q['witness'] = '道藏本《南華真經註疏》卷%s' % cn(vol)
            q['cite'] = '%s；道藏本卷%s' % (SHORT.get(key, '《莊子・%s》' % PIAN_VOL[key][0]), cn(vol))
            s = seg.get(q['id'])
            q['seg'] = ('%d/%d' % (s['hit'], s['n'])) if s else ''
        elif key.startswith('nanzhua_zhushu_'):
            vol = int(key.rsplit('_', 1)[1])
            q['vol'] = vol
            q['grade'] = 'B'
            q['witness'] = '正統道藏本《南華真經註疏》卷%s' % cn(vol)
            q['cite'] = '正統道藏本《南華真經註疏》卷%s' % cn(vol)
            q['bib'] = '郭象註《南華真經註疏》卷%s' % cn(vol)
        elif key == 'chengxuanying_xu':
            q['vol'] = None
            q['grade'] = 'A'
            q['witness'] = '正統道藏本《南華真經註疏》卷首〈疏序〉'
            q['cite'] = '《南華真經疏序》；道藏本卷首'
            q['bib'] = '成玄英《南華真經疏序》'
        else:
            q['vol'] = None
            q['grade'] = SPEC[key][0]
            q['witness'] = SPEC[key][1]
            q['cite'] = SHORT[key]
            q['bib'] = SHORT[key].split('（')[0] if key != 'zhuangzi_zhangyi_xu' else '《莊子章義》序'

    VARIANT = {'q074': '影本作「玄感不疾而速」，錄文作「元感」，兩存'}
    for q in quotes:
        if q['id'] in VARIANT:
            q['variant'] = VARIANT[q['id']]
    for q in quotes:
        if q['key'] in PIAN_VOL:
            q['bib'] = '《莊子・%s》' % PIAN_VOL[q['key']][0]

    io.open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8',
            newline='\n').write(yaml.safe_dump(quotes, allow_unicode=True, sort_keys=False))
    yaml.safe_dump(wit, io.open(os.path.join(HERE, 'witness.yaml'), 'w',
                                encoding='utf-8', newline='\n'),
                   allow_unicode=True, sort_keys=False)

    from collections import Counter
    cq = Counter(q['grade'] for q in quotes)
    cs = Counter(s['grade'] for s in wit['sources'])
    print('quotes by grade', dict(cq), 'total', len(quotes))
    print('sources by grade', dict(cs), 'total', len(wit['sources']))


if __name__ == '__main__':
    main()
