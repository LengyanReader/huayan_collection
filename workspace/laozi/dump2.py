# -*- coding: utf-8 -*-
import sys
import yaml

sys.stdout.reconfigure(encoding='utf-8')
q = yaml.safe_load(open('workspace/laozi/quotes.yaml', encoding='utf-8'))
for x in q:
    if x['id'] >= 'q058':
        print('###', x['id'], x['key'], '|', x['note'])
        print(x['quote'])
        print()
