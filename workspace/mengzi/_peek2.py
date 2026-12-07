# -*- coding: utf-8 -*-
import sys, yaml
sys.stdout.reconfigure(encoding='utf-8')
qs = {q['id']: q for q in yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))}
for i in ('q060', 'q030', 'q037', 'q107'):
    q = qs[i]
    print(i, q['key'], '|', q.get('note'), '|', q['quote'][:60])
for name in ('mengzi_jinxin_shang', 'mengzi_jinxin_xia'):
    t = open('workspace/mengzi/sources/%s.txt' % name, encoding='utf-8').read()
    print(name, '民為貴 at', t.find('民為貴'))
