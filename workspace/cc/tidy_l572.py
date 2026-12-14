# -*- coding: utf-8 -*-
import io
import sys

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
for p in FILES:
    t = io.open(p, encoding='utf-8').read()
    old = '\n\n- 〔L.571〕'
    if old in t:
        io.open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(old, '\n- 〔L.571〕', 1))
        print('tidied', p.split('/')[-1])
