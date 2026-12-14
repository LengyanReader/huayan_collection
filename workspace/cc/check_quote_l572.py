# -*- coding: utf-8 -*-
"""Check quotes in L.572 blocks against T1735 / T10n0279 (tag-stripped, NFKC)."""
import io
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')

FILES = [
    'docs/经学文献/华严经细读/第四会_夜摩天宫_差别因果周/华严经细读_第十九部_昇夜摩天宫品.md',
    'docs/经学文献/华严经细读/第四会_夜摩天宫_差别因果周/华严经细读_第二十部_夜摩宫中偈赞品.md',
    'docs/经学文献/华严经细读/第四会_夜摩天宫_差别因果周/华严经细读_第二十一部_十行品.md',
    'docs/经学文献/华严经细读/第四会_夜摩天宫_差别因果周/华严经细读_第二十二部_十无尽藏品.md',
    'docs/经学文献/华严经细读/第五会_兜率天宫_回向位/华严经细读_第二十五部_十回向品.md',
    'docs/经学文献/华严经细读/第七会_普光明殿_等觉/华严经细读_第三十三部_佛不思议法品.md',
    'docs/经学文献/华严经细读/第七会_普光明殿_等觉/华严经细读_第三十七部_如来出现品.md',
    'docs/经学文献/华严经细读/第八会_普光明殿_离世间/华严经细读_第三十八部_离世间品.md',
]
SRC = io.open('data/references/cbeta_txt/T1735_澄观_华严经疏.txt', encoding='utf-8').read()
SUTRA = io.open('data/references/cbeta/T10n0279.xml', encoding='utf-8').read()


def norm(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = unicodedata.normalize('NFKC', s)
    return re.sub(r'[\s，。、；：！？「」『』（）()〈〉《》\u201c\u201d\x27\u2014\u2026·,.;:!?]', '', s)


N1, N2 = norm(SRC), norm(SUTRA)
SKIP = {'十行', '夜摩（行）', '忉利（住）', '十止', '长养', '功德华聚', '升即不离', '一即一切', '实际', '送出去', '行体', '十行（品 21）'}
bad = []
for p in FILES:
    t = io.open(p, encoding='utf-8').read()
    i = t.find('## 一、')
    j = t.find('## 二、')
    seg = t[i:j]
    for q in re.findall(r'「(.{3,120}?)」', seg):
        if q in SKIP:
            continue
        nq = norm(q)
        if len(nq) < 3:
            continue
        if nq not in N1 and nq not in N2:
            bad.append((p.split('华严经细读_')[-1][:12], q))
print('unmatched:', len(bad))
for f, q in bad:
    print(' ', f, q)
