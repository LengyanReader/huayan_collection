# -*- coding: utf-8 -*-
import sys, yaml, re
sys.stdout.reconfigure(encoding='utf-8')
qs = {q['id']: q for q in yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))}
q = qs['q059']
print(q['id'], q['key'], q.get('note'), '|', q['quote'])
t = open('workspace/mengzi/sources/mengzi_jinxin_xia.txt', encoding='utf-8').read()
parts = re.split(r'(?m)^===\s*(\d+)\s*===\s*$', t)
for i in range(1, len(parts) - 1, 2):
    n = int(parts[i]); body = parts[i + 1].strip().replace('\n', ' ')
    if n in (14, 28, 32):
        print(n, body[:90])
