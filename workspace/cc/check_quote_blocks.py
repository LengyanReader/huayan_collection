# -*- coding: utf-8 -*-
"""Check that every 「…」 quote in the L.571 §一 blocks occurs in underlying text."""
import io
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

P7 = 'docs/经学文献/华严经细读/第七会_普光明殿_等觉/'
P5 = 'docs/经学文献/华严经细读/第五会_兜率天宫_回向位/'
FILES = [
    P7 + '华严经细读_第二十八部_十通品.md',
    P7 + '华严经细读_第二十九部_十忍品.md',
    P7 + '华严经细读_第三十部_阿僧祇品.md',
    P7 + '华严经细读_第三十一部_寿量品.md',
    P7 + '华严经细读_第三十二部_菩萨住处品.md',
    P7 + '华严经细读_第三十四部_十身相海品.md',
    P7 + '华严经细读_第三十五部_随好光明品.md',
    P7 + '华严经细读_第三十六部_普贤行品.md',
    P5 + '华严经细读_第二十三部_升兜率天宫品.md',
    P5 + '华严经细读_第二十四部_兜率宫中偈赞品.md',
]

SRC = io.open('data/references/cbeta_txt/T1735_澄观_华严经疏.txt', encoding='utf-8').read()
SUTRA = io.open('data/references/cbeta/T10n0279.xml', encoding='utf-8').read()


def norm(s):
    return re.sub(r'[\s，。、；：！？「」『』（）()〈〉《》"\'—…·,.;:!?]', '', s)


NSRC, NSUTRA = norm(SRC), norm(SUTRA)
bad = []
for p in FILES:
    t = io.open(p, encoding='utf-8').read()
    i = t.find('## 一、')
    j = t.find('## 二、')
    seg = t[i:j]
    for q in re.findall(r'「(.{3,80}?)」', seg):
        nq = norm(q)
        if len(nq) < 3:
            continue
        if nq not in NSRC and nq not in NSUTRA:
            bad.append((p.split('华严经细读_')[-1][:10], q))
print('unmatched quotes:', len(bad))
for f, q in bad:
    print(' ', f, q)
