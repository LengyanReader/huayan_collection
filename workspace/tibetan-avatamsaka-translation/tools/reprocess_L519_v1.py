#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L.519 v1 再处理：繁体化 + 祖本术语归一 + 译注/信度层（历史保留 zh_pre_v1）。

Usage:
  python reprocess_L519_v1.py
"""

import json
import os
import re
import time

try:
    from zhconv import convert as zh_convert
except ImportError:
    zh_convert = None

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FILES = [os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_trilingual_segments.json')] + [
    os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_trilingual_segments_ch%d.json' % n)
    for n in (14, 15, 16, 17, 18, 19)
]

TERMS = [
    ("བཅོམ་ལྡན་འདས", "bcom ldan 'das", "世尊", "Blessed One", "祖本套语", "A"),
    ("ལྷའི་དབང་པོ་བརྒྱ་བྱིན", "lha'i dbang po brgya byin", "天帝釋", "Śakra, lord of the gods", "祖本作天帝釋，非天主帝釋", "A"),
    ("སེང་གེའི་གདན", "seng ge'i gdan", "師子座", "lion throne", "祖本用「師子座」", "A"),
    ("རྣམ་པར་རྒྱལ་བའི་ཁང་པ", "rnam par rgyal ba'i khang pa", "妙勝殿", "Vaijayanta Hall", "祖本作妙勝殿／勝殿", "A"),
    ("ཕྱོགས་རྣམ་པར་སྣང་བའི་སྙིང་པོ", "phyogs rnam par snang ba'i snying po", "普光明藏", "Universal Light Treasury", "藏文直译「遍照藏」；八十作普光明藏", "B"),
    ("པོག་རེ", "pog re", "墊褥", "cushion", "八十作「十千層級」；异文各照底本〔待核〕", "C"),
    ("གསེར་གྱི་དྲ་བ", "gser gyi dra ba", "金網", "golden net", "八十作十千金網", "A"),
    ("གནམ་ཡོལ", "gnam yol", "帳", "canopy", "八十作十千種帳", "A"),
    ("གདུགས", "gdungs", "蓋", "parasol", "八十作十千種蓋", "A"),
    ("དར་གྱི་ལྡ་ལྡི", "dar gyi lda ldi", "繒綺垂帶", "silk banner", "八十作十千繒綺以為垂帶", "A"),
    ("མུ་ཏིག", "mu tig", "珠", "pearl", "八十作十千珠瓔", "A"),
    ("གོས", "gos", "衣服", "garment", "八十作十千衣服", "A"),
    ("ལྷའི་བུ་མོ", "lha'i bu mo", "天女", "celestial maiden", "八十作十千天子；异文", "B"),
    ("ཚངས་པ", "tshangs pa", "梵王", "Brahmā", "八十作十千梵王", "A"),
    ("འོད་ཟེར", "'od zer", "光明", "rays of light", "八十作十千光明", "A"),
    ("སྟོང་ཕྲག་བཅུ", "stong phrag bcu", "十千", "ten thousand", "数词照祖本，不用阿拉伯数字", "A"),
    ("བྱང་ཆུབ་སེམས་དཔའ", "byang chub sems dpa'", "菩薩", "bodhisattva", "祖本用菩薩", "A"),
    ("སངས་རྒྱས", "sangs rgyas", "佛", "Buddha", "祖本用佛", "A"),
    ("ཆོས", "chos", "法", "Dharma", "祖本用法", "A"),
    ("རྫུ་འཕྲུལ", "rdzu 'phrul", "神變", "miracle", "祖本用神變／神通", "A"),
    ("ཡེ་ཤེས", "ye shes", "智慧", "wisdom", "祖本用智慧", "A"),
    ("རི་རབ", "ri rab", "須彌山", "Mount Sumeru", "祖本用須彌山", "A"),
    ("བྱང་ཆུབ་ཤིང", "byang chub shing", "菩提樹", "Bodhi tree", "祖本用菩提樹", "A"),
    ("འཇིག་རྟེན་གྱི་ཁམས", "'jig rten gyi khams", "世界", "world realm", "祖本用世界", "A"),
]

SAFE_REPL = [
    ("天主帝釋", "天帝釋"),
    ("獅子座", "師子座"),
    ("遍照藏", "普光明藏"),
    ("大梵天眾", "梵王眾"),
]

SEG5_ZH = ("爾時，天帝釋在妙勝殿前遙見世尊前來，即以神通力，於勝殿內化現師子座，名「普光明藏」"
           "〔異文：藏文直譯「遍照藏」〕，以十千墊褥而為莊嚴。\n"
           "十千金網遍佈交絡，十千種帳周遍張設，十千種蓋善為擎持，十千繒綺垂帶極為鮮明。")
SEG5_EN = ("At that time, Śakra, lord of the gods, saw from afar the Blessed One approaching the Vaijayanta Hall. "
           "By the power of his miracle, within the hall he manifested a lion throne named “Universal Light Treasury” "
           "(Tibetan literally “Array of Universal Illumination”), adorned with ten thousand cushions.\n"
           "Ten thousand golden nets were spread everywhere; ten thousand canopies were arranged; ten thousand parasols were well upheld; "
           "ten thousand silk banners were brightly displayed.")


def trad(text):
    if not text:
        return text
    t = zh_convert(text, 'zh-tw') if zh_convert else text
    for a, b in SAFE_REPL:
        t = t.replace(a, b)
    return t


def confidence(s):
    st = s.get('status')
    clean = s.get('zh_clean') or {}
    term = 'conflict:1' if s.get('no') == 5 and s.get('chapter_no') == 18 else ('consistent' if s.get('annotations') else 'unchecked')
    completeness = 'merged' if s.get('merged_into') else ('subunit' if s.get('subunits') or s.get('en_parts') else 'complete')
    fidelity = 'first-ok' if clean.get('complete') else 'unchecked'
    grade = 'D' if st in ('needs_review', 'needs_retry') else 'C'
    return {
        '忠实度': fidelity,
        '术语': term,
        '完整度': completeness,
        '文体': 'polished:L519-v1',
        'grade': grade,
        'basis': 'v1 再处理：繁体＋祖本可控术语；忠实度待 M5 签核',
        'ts': time.strftime('%Y-%m-%dT%H:%M:%S'),
    }


def main():
    report = []
    for path in FILES:
        if not os.path.exists(path):
            continue
        d = json.load(open(path, encoding='utf-8'))
        ch = (d.get('chapter') or {}).get('tibetan_no')
        changed = 0
        for s in d.get('segments') or []:
            s['chapter_no'] = ch
            bo = s.get('bo') or ''
            present = [t for t in TERMS if t[0] in bo]
            ann = [{'bo': b, 'wylie': w, 'zh': z, 'en': e, 'note': n, 'grade': g}
                   for b, w, z, e, n, g in present][:10]
            if ann:
                s['annotations'] = ann
            if s.get('zh'):
                if 'zh_pre_v1' not in s:
                    s['zh_pre_v1'] = s['zh']
                if ch == 18 and s.get('no') == 5:
                    s['zh'] = SEG5_ZH
                    s['en'] = SEG5_EN
                else:
                    s['zh'] = trad(s['zh'])
                changed += 1
            if s.get('en') and 'en_pre_v1' not in s:
                s['en_pre_v1'] = s['en']
            s['style_version'] = 'v1'
            win = s.get('window') or [s.get('no'), s.get('no')]
            if s.get('merged_into'):
                s['zh_compose'] = 'merged-into:%d' % s['merged_into']
            elif win[1] > win[0]:
                s['zh_compose'] = 'window:%d-%d' % (win[0], win[1])
            elif s.get('subunits'):
                s['zh_compose'] = 'subunits:%d' % len(s['subunits'])
            elif s.get('en_parts'):
                s['zh_compose'] = 'en_parts:%d' % len(s['en_parts'])
            else:
                s['zh_compose'] = 'single'
            if s.get('zh') or s.get('en'):
                s['confidence'] = confidence(s)
        if changed:
            open(path, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
            report.append({'file': os.path.basename(path), 'chapter': ch, 'segments': len(d.get('segments') or []), 'changed': changed})
    out = os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_v1_reprocess_L519.json')
    open(out, 'w', encoding='utf-8').write(json.dumps({'batch': 'L.519', 'date': time.strftime('%Y-%m-%d'), 'report': report}, ensure_ascii=False, indent=1))
    print(json.dumps(report, ensure_ascii=False, indent=1))
    print('written', out)


if __name__ == '__main__':
    main()