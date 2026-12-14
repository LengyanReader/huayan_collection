# -*- coding: utf-8 -*-
"""Repair the 15 §3.1 rows using the pristine text from git HEAD."""
import io
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

p = 'docs/经学文献/华严经细读/华严经细读_系列总纲.md'
old = subprocess.run(['git', 'show', 'HEAD:' + p], capture_output=True).stdout.decode('utf-8')
old_lines = old.split('\n')

FIX = [
    ('第二十七部：十回向品', '23', 25, '二十五'),
    ('第二十八部：十地品', '24', 26, '二十六'),
    ('第二十九部：十定品', '25', 27, '二十七'),
    ('第三十部：十通品', '26', 28, '二十八'),
    ('第三十一部：十忍品', '27', 29, '二十九'),
    ('第三十二部：阿僧祇品', '28', 30, '三十'),
    ('第三十三部：寿量品', '29', 31, '三十一'),
    ('第三十四部：菩萨住处品', '30', 32, '三十二'),
    ('第三十五部：佛不思议法品', '31', 33, '三十三'),
    ('第三十六部：十身相海品', '32', 34, '三十四'),
    ('第三十七部：随好光明品', '33', 35, '三十五'),
    ('第三十八部：普贤行品', '34', 36, '三十六'),
    ('第三十九部：如来出现品', '35', 37, '三十七'),
    ('第三十八部：离世间品', '36', 38, '三十八'),
    ('第三十九部：入法界品', '37', 39, '三十九'),
]

orig = {}
for line in old_lines:
    for label, oldpin, newno, cn in FIX:
        if line.startswith('| ' + label + ' | ' + oldpin + ' |'):
            orig[label] = line
            break

cur = io.open(p, encoding='utf-8').read().split('\n')
fixed = 0
for i, line in enumerate(cur):
    m = re.match(r'^\| 第([一二三四五六七八九十]+)部：(.+?) \| (\d+) \|', line)
    if not m:
        continue
    for label, oldpin, newno, cn in FIX:
        if label.endswith('：' + m.group(2)) and orig.get(label):
            o = orig[label]
            tail = o.split('|', 3)[3]  # keep ' status | address |'
            cur[i] = '| 第%s部：%s | %d |%s' % (cn, m.group(2), newno, tail)
            fixed += 1
            break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(cur))
print('repaired', fixed)
for line in cur:
    if line.startswith('| 第二十五部：十回向品') or line.startswith('| 第三十九部：入法界品'):
        print(line[:160])
