# -*- coding: utf-8 -*-
import sys, yaml, collections
sys.stdout.reconfigure(encoding='utf-8')
qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
print('total', len(qs), 'unique ids', len({q['id'] for q in qs}))
c = collections.Counter((q.get('note'), q['quote'][:20]) for q in qs)
for k, v in c.items():
    if v > 1:
        print(v, k)
