# -*- coding: utf-8 -*-
"""Enrich kongzi/manifest.json with quote-gate metadata (tier, hash registry, notes)."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
MP = os.path.join(HERE, 'manifest.json')

TIERS = {
    'kongzi_jiayu_': 'C',
    'lunyu_zhushu_': 'C',
}

NOTES = {
    'shiji_': '《史記》維基文庫點校本，數字代本；引文照錄，字形不歸一。',
    'zuozhuan_': '《春秋左氏傳》維基文庫本，底本句讀作「．」；正文引用改用現代標點，字形照錄。',
    'chunqiu_': '《春秋經》維基文庫本，數字代本。',
    'guoyu_': '《國語》維基文庫本，數字代本；書中稱孔丘多作「仲尼」。',
    'liji_': '《禮記》維基文庫本，數字代本。',
    'kongzi_jiayu_': '《孔子家語》維基文庫本，數字代本，頁內夾有舊注；材料層次屬魏晉傳本，只作後世材料層（C）。',
    'suishu_': '《隋書（四庫全書本）》維基文庫本，數字代本，底本無句讀；引文標點為本文所加。',
    'lunyu_zhushu_': '《論語注疏（四庫全書本）》維基文庫本，數字代本，含何晏集解與邢昺疏。',
    'hanshu_': '《漢書》維基文庫本，數字代本。',
    'lunyu_': '《論語》維基文庫本（分章標號如「一之二」），數字代本；字形照錄（爲／説／衆等不歸一）。',
    'mengzi_': '《孟子》維基文庫本，數字代本。',
    'xunzi_': '《荀子》維基文庫本，數字代本。',
    'jiutangshu_': '《舊唐書》維基文庫本，數字代本；所載為開元二十七年追諡。',
    'songshi_': '《宋史》維基文庫本，數字代本；所載為宋代廟祀與加諡。',
    'shangshu_': '《尚書》維基文庫本，數字代本。',
}


def tier_of(key):
    for prefix, tier in TIERS.items():
        if key.startswith(prefix):
            return tier
    return 'B'


def note_of(key):
    for prefix, note in NOTES.items():
        if key.startswith(prefix):
            return note
    return ''


def main():
    m = json.load(open(MP, encoding='utf-8'))
    for key, item in m.items():
        hashes = {}
        for suffix in ('txt', 'wiki.txt'):
            p = os.path.join(HERE, 'sources', '%s.%s' % (key, suffix))
            if os.path.isfile(p):
                hashes[suffix] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        item['sha256'] = hashes
        item['usable_for_quotes'] = True
        item['evidence_tier'] = tier_of(key)
        item['edition_note'] = note_of(key)
        txt = os.path.join(HERE, 'sources', key + '.txt')
        item['chars'] = len(open(txt, encoding='utf-8').read())
    json.dump(m, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    from collections import Counter
    print('entries', len(m), 'tiers', Counter(v['evidence_tier'] for v in m.values()))


if __name__ == '__main__':
    main()
