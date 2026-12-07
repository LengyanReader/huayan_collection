# -*- coding: utf-8 -*-
"""Build witness.yaml (per-source edition / facsimile / grade) and stamp every
quote with its volume, short citation and reliability grade.

Tier scale (same as the Zhuangzi article):
  A  影本親核  — read off a photographic reproduction, edition/volume/page noted.
  B  定本錄文  — transcription of a definite edition, checked in that edition's
                text system (here: 楊倞注本 and 王先謙集解 清光緒十七年刻本).
  C  通行錄文  — digital transcription with only a broad exemplar; index only.
  D  轉引      — second-hand.
This batch sets no A: no facsimile page was collated by eye, so the facsimile
identifiers are recorded for later verification but the grades stop at B.
"""
import io
import json
import os
import re
import sys
import unicodedata

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

# 白文篇 -> (篇名, 楊倞本篇次, 集解卷, 集解 key)
PIAN = {
    'xz_01_quanxue': ('勸學', 1, 1), 'xz_02_xiushen': ('修身', 2, 1),
    'xz_03_bugou': ('不苟', 3, 2), 'xz_04_rongru': ('榮辱', 4, 2),
    'xz_05_feixiang': ('非相', 5, 3), 'xz_06_feishierzi': ('非十二子', 6, 3),
    'xz_07_zhongni': ('仲尼', 7, 3), 'xz_09_ruxiao': ('儒效', 8, 4),
    'xz_10_wangzhi': ('王制', 9, 5), 'xz_11_fuguo': ('富國', 10, 6),
    'xz_12_wangba': ('王霸', 11, 7), 'xz_13_jundao': ('君道', 12, 8),
    'xz_14_chendao': ('臣道', 13, 9), 'xz_15_zhishi': ('致士', 14, 9),
    'xz_16_yibing': ('議兵', 15, 10), 'xz_17_qiangguo': ('彊國', 16, 11),
    'xz_18_tianlun': ('天論', 17, 11), 'xz_19_zhenglun': ('正論', 18, 12),
    'xz_23_lilun': ('禮論', 19, 13), 'xz_20_yuelun': ('樂論', 20, 14),
    'xz_21_jiebi': ('解蔽', 21, 15), 'xz_22_zhengming': ('正名', 22, 16),
    'xz_26_xinge': ('性惡', 23, 17), 'xz_31_junzi': ('君子', 24, 17),
    'xz_08_chengxiang': ('成相', 25, 18), 'xz_32_fu': ('賦', 26, 18),
    'xz_29_dalue': ('大略', 27, 19), 'xz_24_yousuo': ('宥坐', 28, 20),
    'xz_25_zidao': ('子道', 29, 20), 'xz_27_faxing': ('法行', 30, 20),
    'xz_28_aigong': ('哀公', 31, 20), 'xz_30_yaowen': ('堯問', 32, 20),
}

# key -> (grade, edition, facsimile, note)
SPEC = {
    'xz_yangxu': ('B', '楊倞《荀子序》，楊倞注本卷首', [],
                  '錄文底本未署；與《荀子集解》卷首楊序對讀，文同。'),
    'liuxiang_xulu': ('B', '劉向《孫卿書敘錄》，附《荀子集解》卷首', [],
                      '錄文底本未署；與集解所附劉向敘錄對讀。'),
    'jj_00_xu': ('B', '清光緒十七年刻本《荀子集解》卷首王先謙序',
                 ['02091525.cn'], '影本為 IA 清光緒十七年刻本十冊之一；序文未逐葉目驗。'),
    'jj_00_lilue': ('B', '清光緒十七年刻本《荀子集解》例略',
                    ['02091525.cn'], '例略詳列所據舊本；影本冊次待核〔待核〕。'),
    'jj_17': ('B', '清光緒十七年刻本《荀子集解》卷十七（性惡、君子）',
              ['02091532.cn'], '楊倞注文；影本冊次待核〔待核〕。'),
    'shiji_074': ('B', '《史記》卷七十四〈孟子荀卿列傳〉，中華書局點校本', [],
                  '點校本錄文；明刻本影印另存 IA，未逐葉對校。'),
    'shiji_087': ('B', '《史記》卷八十七〈李斯列傳〉，中華書局點校本', [],
                  '點校本錄文。'),
    'hanshu_030': ('C', '《漢書》卷三十〈藝文志〉', [], '通行錄文。'),
    'zhanguoce_chu4': ('B', '《戰國策》卷十四〈楚策四〉，士禮居叢書本', [],
                       '士禮居叢書本錄文；影本待核。'),
    'yantielun_04': ('C', '《鹽鐵論》卷四〈毀學〉', [], '通行錄文。'),
    'zhuzi_yulei_137': ('C', '《朱子語類》卷一百三十七〈戰國漢唐諸子〉', [],
                        '通行錄文。'),
    'siku_091': ('B', '《欽定四庫全書總目》卷九十一〈子部・儒家類〉（浙本）', [],
                 '浙本錄文。'),
    'hanyu_duxun': ('C', '韓愈〈讀荀〉', [], '通行錄文。'),
    'sushi_xunqinglun': ('C', '蘇軾〈荀卿論〉', [], '通行錄文。'),
    'bianxunzi': ('C', '〈辨荀子〉', [], '通行錄文；撰者與出處待核，篇首有「50%」字樣，係底本殘痕。'),
    'du_xunzi_shuhou': ('C', '〈讀荀子書後〉', [], '通行錄文；撰者與出處待核，文中稱引汪中、章太炎、嚴復。'),
    'shuxue': ('C', '汪中《述學・荀卿子通論》', [],
               '通行錄文；《述學》為汪中文集，底本未署。'),
}

SHORT = {
    'xz_yangxu': '楊倞〈荀子序〉',
    'liuxiang_xulu': '劉向〈孫卿書敘錄〉',
    'jj_00_xu': '王先謙〈荀子集解序〉',
    'jj_00_lilue': '王先謙〈荀子集解例略〉',
    'jj_17': '《荀子集解》卷十七（楊倞注）',
    'shiji_074': '《史記》卷七十四',
    'shiji_087': '《史記》卷八十七',
    'hanshu_030': '《漢書》卷三十',
    'zhanguoce_chu4': '《戰國策》卷十四〈楚策四〉',
    'yantielun_04': '《鹽鐵論》卷四〈毀學〉',
    'zhuzi_yulei_137': '《朱子語類》卷一百三十七',
    'siku_091': '《四庫全書總目》卷九十一',
    'hanyu_duxun': '韓愈〈讀荀〉',
    'sushi_xunqinglun': '蘇軾〈荀卿論〉',
    'bianxunzi': '〈辨荀子〉',
    'du_xunzi_shuhou': '〈讀荀子書後〉',
    'shuxue': '汪中《述學・荀卿子通論》',
}

CN = {}
_d = '〇一二三四五六七八九'
for _n in range(1, 33):
    if _n < 10:
        CN[_n] = _d[_n]
    elif _n == 10:
        CN[_n] = '十'
    elif _n < 20:
        CN[_n] = '十' + _d[_n % 10]
    else:
        CN[_n] = _d[_n // 10] + '十' + (_d[_n % 10] if _n % 10 else '')


def key(s):
    return ''.join(ch for ch in s if not ch.isspace()
                   and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


def segment_coverage(quote, text):
    """Split the quote into clauses and count how many occur in the 集解 卷."""
    parts = [p for p in re.split(r'[，。；：！？]', quote) if len(key(p)) >= 4]
    if not parts:
        return 0, 0
    t = key(text)
    hit = sum(1 for p in parts if key(p) in t)
    return hit, len(parts)


def main():
    quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    used = {}
    for q in quotes:
        used.setdefault(q['key'], []).append(q['id'])

    jj_cache = {}
    segout = {}

    def jj_text(vol):
        if vol not in jj_cache:
            p = os.path.join(HERE, 'sources', 'jj_%02d.txt' % vol)
            jj_cache[vol] = open(p, encoding='utf-8').read()
        return jj_cache[vol]

    wit = {'tiers': {
        'A': '影本親核：引文逐字讀自影本，記版本、卷、頁。',
        'B': '定本錄文：所據為明確刻本或點校本，並經該版本系統比對。',
        'C': '通行錄文：數位錄文，底本僅大致可指，作索引而不作定讞。',
        'D': '轉引：由他書或前人論述轉引，未見原篇。',
    }, 'note': '本批未目驗影本，故最高為 B；影本編號備列，以俟覆核。', 'sources': []}

    for keyname, ids in sorted(used.items()):
        if keyname in PIAN:
            pian, num, vol = PIAN[keyname]
            tg = 0
            tn = 0
            for q in quotes:
                if q['id'] in ids:
                    h, n = segment_coverage(q['quote'], jj_text(vol))
                    q['seg'] = '%d/%d' % (h, n)
                    q['vol'] = vol
                    q['grade'] = 'B'
                    q['witness'] = '楊倞注本《荀子》卷%s〈%s〉' % (CN[vol], pian)
                    q['cite'] = '《荀子・%s》' % pian
                    q['bib'] = '《荀子・%s》' % pian
                    segout[q['id']] = {'vol': vol, 'hit': h, 'n': n}
                    tg += h
                    tn += n
            rec = {
                'id': keyname, 'title': '《荀子・%s》' % pian,
                'edition': '楊倞注本《荀子》卷%s〈%s〉（維基文庫錄文，注文已刪；底本未署）'
                           % (CN[vol], pian),
                'facsimile': [], 'grade': 'B',
                'grade_note': ('錄文底本未署，故不列 A；已按句讀切分與清光緒十七年刻本'
                               '《荀子集解》卷%s 對讀（%d/%d 段見）。影本：IA '
                               '02091525.cn–02091534.cn 十冊，冊次待核〔待核〕。'
                               % (CN[vol], tg, tn)),
                'vol': vol, 'quotes': ids,
            }
        else:
            g, ed, fac, note = SPEC[keyname]
            rec = {'id': keyname, 'title': ed.split('，')[0], 'edition': ed,
                   'facsimile': fac, 'grade': g, 'grade_note': note,
                   'vol': None, 'quotes': ids}
            for q in quotes:
                if q['id'] in ids:
                    q['vol'] = None
                    q['grade'] = g
                    q['witness'] = ed
                    q['cite'] = SHORT[keyname]
                    q['bib'] = SHORT[keyname]
        wit['sources'].append(rec)

    io.open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8',
            newline='\n').write(yaml.safe_dump(quotes, allow_unicode=True, sort_keys=False))
    yaml.safe_dump(wit, io.open(os.path.join(HERE, 'witness.yaml'), 'w',
                                encoding='utf-8', newline='\n'),
                   allow_unicode=True, sort_keys=False)
    json.dump(segout, open(os.path.join(HERE, 'segcov.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    from collections import Counter
    cq = Counter(q['grade'] for q in quotes)
    cs = Counter(s['grade'] for s in wit['sources'])
    print('quotes by grade', dict(cq), 'total', len(quotes))
    print('sources by grade', dict(cs), 'total', len(wit['sources']))
    print('seg coverage', sum(v['hit'] for v in segout.values()),
          '/', sum(v['n'] for v in segout.values()))


if __name__ == '__main__':
    main()
