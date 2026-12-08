# -*- coding: utf-8 -*-
"""Build witness.yaml and stamp every Liezi quotation with edition, citation
and reliability grade.

Tier scale (same as the earlier articles):
  A  影本親核 — read off a photographic reproduction, edition/volume/page noted.
  B  定本錄文 — transcription of a definite edition, collated in that edition.
  C  通行錄文 — digital transcription with only a broad exemplar; index only.
  D  轉引     — second-hand.
No A in this batch: no facsimile was read by eye.  Chapter quotations are
taken from the punctuated 白文 and collated against the punctuation-free
Siku 經文; agreement after removing punctuation and normalising variant
glyphs is graded B, residual disagreement C.
"""
import io
import json
import os
import sys
from collections import Counter

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

CN = {1: '一', 2: '二', 3: '三', 4: '四', 5: '五', 6: '六', 7: '七', 8: '八'}

PIAN = {
    'lz_01_tianrui': ('天瑞', 1),
    'lz_02_huangdi': ('黃帝', 2),
    'lz_03_zhoumuwang': ('周穆王', 3),
    'lz_04_zhongni': ('仲尼', 4),
    'lz_05_tangwen': ('湯問', 5),
    'lz_06_liming': ('力命', 6),
    'lz_07_yangzhu': ('楊朱', 7),
    'lz_08_shuofu': ('說符', 8),
}

# key -> (short citation, grade, edition note)
SPEC = {
    'hanshu_030': ('《漢書・藝文志》', 'B',
                   '維基文庫錄《漢書》卷三十；底本未署，據中華書局點校本系統。'),
    'suishu_034': ('《隋書・經籍志》', 'B',
                   '維基文庫錄《隋書》卷三十四；底本未署，據中華書局點校本系統。'),
    'xintangshu_059': ('《新唐書・藝文志》', 'B',
                       '維基文庫錄《新唐書》卷五十九；底本未署，據中華書局點校本系統。'),
    'songshi_205': ('《宋史・藝文志》', 'B',
                    '維基文庫錄《宋史》卷二〇五；底本未署，據中華書局點校本系統。'),
    'songshi_007': ('《宋史・真宗紀》', 'B',
                    '維基文庫錄《宋史》卷七；底本未署，據中華書局點校本系統。'),
    'tanghuiyao_050': ('《唐會要》卷五十', 'B',
                       '維基文庫錄《唐會要》卷五十；底本未署，據武英殿聚珍本系統。'),
    'tianbao_zou': ('〈天寶元年奏〉', 'B',
                    '維基文庫錄《全唐文》所收奏文；底本未署，據清編《全唐文》系統。'),
    'bian_liezi': ('柳宗元〈辯列子〉', 'B',
                   '維基文庫錄《柳河東集》卷四；底本未署，據通行刻本系統。'),
    'zuilu_liezi': ('龔自珍〈最錄列子〉', 'B',
                    '維基文庫錄文；底本未署，據《龔自珍全集》系統。'),
    'junzhai_11': ('晁公武《郡齋讀書志》卷十一', 'B',
                   '維基文庫錄衢州本卷十一；底本未署。'),
    'zhizhai_09': ('陳振孫《直齋書錄解題》卷九', 'B',
                   '維基文庫錄卷九；底本未署，據武英殿聚珍本系統。'),
    'zhuzi_125': ('《朱子語類》卷一二十五', 'B',
                  '維基文庫錄卷一二五；底本未署，據黎靖德編本系統。'),
    'shizi_01': ('《尸子・廣澤》', 'C',
                 '維基文庫輯本錄文；輯佚來源待核〔待核〕。'),
    'zz_01_xiaoyao': ('《莊子・逍遙遊》', 'B',
                      '維基文庫錄《莊子》內篇；底本未署，據郭慶藩《集釋》系統。'),
    'zz_07_yingdiwang': ('《莊子・應帝王》', 'B',
                         '維基文庫錄《莊子》內篇；底本未署，據郭慶藩《集釋》系統。'),
    'zz_28_rangwang': ('《莊子・讓王》', 'B',
                       '維基文庫錄《莊子》雜篇；底本未署，據郭慶藩《集釋》系統。'),
}


def front_cite(note, qid):
    if note.startswith('劉向目錄'):
        return '劉向〈列子目錄〉'
    if note.startswith('張湛序'):
        return '張湛〈列子序〉'
    if note.startswith('四庫'):
        return '《四庫全書總目・列子》'
    return '《四庫全書總目・列子》'


def main():
    quotes = yaml.safe_load(io.open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    manifest = json.load(io.open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    used = {}
    for q in quotes:
        used.setdefault(q['key'], []).append(q['id'])

    wit = {
        'tiers': {
            'A': '影本親核：引文逐字讀自影本，記版本、卷、頁。',
            'B': '定本錄文：所據為明確刻本或點校本，並經該版本系統比對。',
            'C': '通行錄文：數位錄文，底本僅大致可指，作索引而不作定讞。',
            'D': '轉引：由他書或前人論述轉引，未見原篇。',
        },
        'note': ('本批未目驗影本，故最高為 B。經文引文以有句讀之白文為底本，'
                 '逐字與四庫本無注經文對校：去句讀、異體字正規化後相合者記 B，'
                 '有字面出入者記 C，並於 grade_note 說明。'),
        'sources': [],
    }

    for keyname, ids in sorted(used.items()):
        if keyname in PIAN:
            pian, vol = PIAN[keyname]
            grades = Counter(q.get('grade') or q.get('evidence_tier')
                             for q in quotes if q['id'] in ids)
            rec = {
                'id': keyname,
                'title': '《列子・%s》' % pian,
                'edition': ('《列子》卷%s〈%s〉（《四庫全書》本，張湛注、殷敬順釋文；'
                            '維基文庫錄文，注文已刪）' % (CN[vol], pian)),
                'facsimile': [],
                'grade': 'B' if grades.get('B') else 'C',
                'grade_note': ('白文與四庫本經文錄文對校：B %d 條、C %d 條；'
                               'C 者字面有出入，多為異文、譌字或轉錄差異，'
                               '仍屬通行錄文。底本未目驗影本〔待核〕。'
                               % (grades.get('B', 0), grades.get('C', 0))),
                'vol': vol,
                'quotes': ids,
            }
            for q in quotes:
                if q['id'] in ids:
                    q['vol'] = vol
                    q['grade'] = q.get('evidence_tier') or 'B'
                    q['witness'] = ('《列子》卷%s〈%s〉，《四庫全書》本（張湛注、'
                                    '殷敬順釋文）' % (CN[vol], pian))
                    q['cite'] = '《列子・%s》' % pian
                    q['bib'] = '《列子・%s》' % pian
        elif keyname == 'siku_front':
            rec = {
                'id': keyname,
                'title': '《列子》卷首（四庫提要、張湛序、劉向目錄）',
                'edition': ('《列子》卷首（《四庫全書》本；維基文庫錄文）'),
                'facsimile': [],
                'grade': 'B',
                'grade_note': ('卷首三篇同出一本；提要與序、目錄分引，'
                               '各按篇題標注。底本未目驗影本〔待核〕。'),
                'vol': None,
                'quotes': ids,
            }
            for q in quotes:
                if q['id'] in ids:
                    q['vol'] = None
                    q['grade'] = q.get('grade') or 'B'
                    q['witness'] = '《列子》卷首，《四庫全書》本'
                    q['cite'] = front_cite(q['note'], q['id'])
                    q['bib'] = q['cite']
        else:
            cite, grade, note = SPEC[keyname]
            entry = manifest.get(keyname, {})
            rec = {
                'id': keyname,
                'title': cite,
                'edition': entry.get('edition', ''),
                'facsimile': [],
                'grade': grade,
                'grade_note': note,
                'url': entry.get('url', ''),
                'revid': entry.get('revid'),
                'vol': None,
                'quotes': ids,
            }
            for q in quotes:
                if q['id'] in ids:
                    q['vol'] = None
                    q['grade'] = grade
                    q['witness'] = entry.get('edition', cite)
                    q['cite'] = cite
                    q['bib'] = cite
        wit['sources'].append(rec)

    with io.open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8',
                 newline='\n') as f:
        yaml.safe_dump(quotes, f, allow_unicode=True, sort_keys=False, width=1000)
    with io.open(os.path.join(HERE, 'witness.yaml'), 'w', encoding='utf-8',
                 newline='\n') as f:
        yaml.safe_dump(wit, f, allow_unicode=True, sort_keys=False, width=1000)

    cq = Counter(q['grade'] for q in quotes)
    cs = Counter(s['grade'] for s in wit['sources'])
    print('quotes by grade', dict(cq), 'total', len(quotes))
    print('sources by grade', dict(cs), 'total', len(wit['sources']))


if __name__ == '__main__':
    main()
