# -*- coding: utf-8 -*-
"""Clarify old total-CJK figures on the four articles without a §八 anchor."""
import io
import sys

sys.stdout.reconfigure(encoding='utf-8')

SPEC = [
    ('docs/经学文献/华严经细读/第一会_菩提场_所信因果周/华严经细读_第一部_世主妙严品.md',
     '本篇 §七 所记 152,438 系「含引文与注释」之总 CJK，非品文净口径，两存不裁。'),
    ('docs/经学文献/华严经细读/第二会_普光明殿_差别因果周/华严经细读_第十部_菩萨问明品.md',
     '本篇 §八·数据层所记 43,468 系「含引文与注释」之总 CJK，非品文净口径，两存不裁。'),
    ('docs/经学文献/华严经细读/第二会_普光明殿_差别因果周/华严经细读_第十一部_净行品.md',
     '本篇 §八·数据层所记 30,941 系「含引文与注释」之总 CJK，非品文净口径，两存不裁。'),
    ('docs/经学文献/华严经细读/第二会_普光明殿_差别因果周/华严经细读_第十二部_贤首品.md',
     '本篇 §八·数据层所记 65,945 系历史整篇（含引文与注释）之总 CJK，非品文净口径，两存不裁。'),
]

for p, extra in SPEC:
    t = io.open(p, encoding='utf-8').read()
    marker = '同尺复算见 `华严经细读_三十九品实测总表.md`。'
    if extra in t:
        print('already', p)
        continue
    assert marker in t, p
    t = t.replace(marker, marker + extra, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('patched', p)
