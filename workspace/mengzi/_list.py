# -*- coding: utf-8 -*-
import sys
import yaml
sys.stdout.reconfigure(encoding='utf-8')
want = set('q002 q003 q008 q017 q018 q019 q020 q021 q025 q030 q031 q032 q034 q035 q036 q039 q040 q041 q042 q057 q061 q062 q111'.split())
for q in yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8')):
    if q['id'] in want:
        print('%s | %s | %s' % (q['id'], q.get('source'), q['quote'][:110].replace('\n', ' ')))
