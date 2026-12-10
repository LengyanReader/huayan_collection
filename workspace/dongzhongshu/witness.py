# -*- coding: utf-8 -*-
"""Build witness.yaml for the Dong Zhongshu article and stamp each quotation.

Grade scale (same as the earlier articles):
  A  影本親核 — read off a photographic reproduction, edition/volume/page noted.
  B  定本錄文 — transcription of a definite edition, collated in that edition.
  C  通行錄文 — digital transcription with only a broad exemplar; index only.
  D  轉引     — second-hand.
No A in this batch.  《春秋繁露》 quotations take the punctuated 維基文庫
點校本 as the reading text, collated character by character against the
punctuation-free 文淵閣《四庫全書》本 and the 四部叢刊景武英殿聚珍本 of the
same volume: agreement after removing punctuation and normalising variant
glyphs is B, residual divergence is C (mostly 異文、避諱字或缺字).
"""
import io
import json
import os
import re
import sys
from collections import Counter

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

CN = {1: '一', 2: '二', 3: '三', 4: '四', 5: '五', 6: '六', 7: '七', 8: '八',
      9: '九', 10: '十', 11: '十一', 12: '十二', 13: '十三', 14: '十四',
      15: '十五', 16: '十六', 17: '十七'}

# key -> (cite, grade, edition note)
SPEC = {
    'hs_056': ('《漢書》卷五十六〈董仲舒傳〉', 'B',
               '維基文庫錄《漢書》卷五十六；正文為班固書，顏師古注已刪，不入引文。'),
    'hs_030': ('《漢書》卷三十〈藝文志〉', 'B',
               '維基文庫錄《漢書》卷三十；儒家類、春秋類著錄。'),
    'hs_027': ('《漢書》卷二十七〈五行志〉', 'B',
               '維基文庫錄《漢書》卷二十七；五行志上下，引董仲舒災異說。'),
    'hs_024': ('《漢書》卷二十四〈食貨志〉', 'B',
               '維基文庫錄《漢書》卷二十四上；限民名田、去奴婢語在此。'),
    'hs_006': ('《漢書》卷六〈武帝紀〉', 'B',
               '維基文庫錄《漢書》卷六；贊語「罷黜百家，表章六經」在此，非董奏。'),
    'hs_088': ('《漢書》卷八十八〈儒林傳〉', 'B',
               '維基文庫錄《漢書》卷八十八；公孫弘請置博士弟子員、董仲舒弟子。'),
    'hs_075': ('《漢書》卷七十五〈眭兩夏侯京翼李傳〉', 'B',
               '維基文庫錄《漢書》卷七十五；夏侯始昌、夏侯勝說災異。'),
    'sj_121': ('《史記》卷一百二十一〈儒林列傳〉', 'B',
               '維基文庫點校本《史記》卷一百二十一。'),
    'lunheng_13': ('《論衡・本性》', 'C',
                  '維基文庫錄《論衡》卷三本性篇；通行錄文，〔〕為校補符號，引文存其字而去其符。'),
    'lunheng_43': ('《論衡・變動》', 'C',
                   '維基文庫錄《論衡》卷十五變動篇；通行錄文。'),
    'zhuzi_137': ('《朱子語類》卷一百三十七', 'B',
                  '維基文庫錄卷一百三十七〈戰國漢唐諸子〉；底本未署，據黎靖德編本系統。'),
    'siku_029': ('《欽定四庫全書總目》卷二十九', 'B',
                 '維基文庫錄浙本卷二十九經部春秋類四；〈春秋繁露〉提要。'),
    'chongwen_02': ('《崇文總目》卷二', 'B',
                    '維基文庫錄四庫全書本卷二；〈春秋繁露〉條，錄文無句讀。'),
    'zhizhai_03': ('陳振孫《直齋書錄解題》卷三', 'B',
                   '維基文庫錄卷三春秋類；〈春秋繁露〉條。'),
    'suishu_032': ('《隋書》卷三十二〈經籍志〉', 'B',
                   '維基文庫錄《隋書》卷三十二；春秋類著錄。'),
    'yuhai_040': ('王應麟《玉海》卷四十', 'B',
                  '維基文庫錄四庫全書本卷四十藝文春秋；董仲舒春秋決獄條。'),
    'jingyikao_171': ('朱彝尊《經義考》卷一百七十一', 'B',
                      '維基文庫錄四庫全書本卷一百七十一；春秋繁露、春秋決事條，錄文無句讀。'),
    'taiping_640': ('《太平御覽》卷六百四十', 'B',
                    '維基文庫錄四庫全書本卷六百四十刑法部決獄；存董仲舒決獄二事，錄文無句讀。'),
}


def strip_di(pian):
    return re.sub(r'第[一二三四五六七八九十百]+$', '', pian).strip()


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
        'note': ('本批未目驗影本，故最高為 B。《春秋繁露》引文以維基文庫點校本'
                 '（有句讀）為讀本，逐字與文淵閣《四庫全書》本、四部叢刊景武英殿'
                 '聚珍本同卷經文對校：去句讀、異體字正規化後相合者記 B，'
                 '有字面出入者記 C，並於 grade_note 說明。史傳、史志、目錄與'
                 '宋以降評議各從其錄文。'),
        'sources': [],
    }

    for keyname, ids in sorted(used.items()):
        if keyname.startswith('fD_'):
            vol = int(keyname.split('_')[1])
            for q in quotes:
                if q['id'] not in ids:
                    continue
                pian = strip_di(q['pian'] or '')
                q['vol'] = vol
                q['grade'] = q.get('evidence_tier') or 'B'
                q['pian'] = pian
                q['cite'] = '《春秋繁露・%s》' % pian
                q['bib'] = q['cite']
                q['witness'] = ('《春秋繁露》卷%s〈%s〉（維基文庫點校本；'
                                '四庫本、四部叢刊本同卷對校）' % (CN[vol], pian))
            grades = Counter(q['grade'] for q in quotes if q['id'] in ids)
            rec = {
                'id': keyname,
                'title': '《春秋繁露》卷%s' % CN[vol],
                'edition': ('維基文庫《春秋繁露》點校本卷%s（標點為維基文庫用戶所加）；'
                            '文淵閣《四庫全書》本、四部叢刊景武英殿聚珍本同卷對校'
                            % CN[vol]),
                'facsimile': [],
                'grade': 'B' if grades.get('B') else 'C',
                'grade_note': ('點校本文句與四庫本、叢刊本對校：B %d 條、C %d 條；'
                               'C 者字面有出入，多為異文、避諱字或缺字，'
                               '仍屬通行錄文。底本未目驗影本〔待核〕。'
                               % (grades.get('B', 0), grades.get('C', 0))),
                'vol': vol,
                'quotes': ids,
                'url': manifest.get(keyname, {}).get('url', ''),
                'revid': manifest.get(keyname, {}).get('revid'),
            }
        elif keyname == 'fL_17':
            rec = {
                'id': keyname,
                'title': '《春秋繁露》卷十七（樓鑰跋）',
                'edition': ('文淵閣《四庫全書》本《春秋繁露》卷十七附樓鑰〈跋〉'
                            '（維基文庫錄文）'),
                'facsimile': [],
                'grade': 'B',
                'grade_note': '樓鑰嘉定三年跋，四庫本與四部叢刊本並見；底本未目驗影本〔待核〕。',
                'vol': 17,
                'quotes': ids,
            }
            for q in quotes:
                if q['id'] in ids:
                    q['vol'] = 17
                    q['grade'] = 'B'
                    q['pian'] = '樓鑰跋'
                    q['cite'] = '樓鑰〈春秋繁露跋〉'
                    q['bib'] = q['cite']
                    q['witness'] = ('《春秋繁露》卷十七附〈樓鑰跋〉，'
                                    '文淵閣《四庫全書》本')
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
                    q['pian'] = None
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
