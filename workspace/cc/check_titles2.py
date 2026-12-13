# -*- coding: utf-8 -*-
import sys

import yaml
from opencc import OpenCC

sys.stdout.reconfigure(encoding='utf-8')

ids = {'zhougong', 'kongzi', 'mengzi', 'laozi', 'zhuangzi', 'xunzi', 'liezi',
       'dongzhongshu', 'lv', 'zsf', 'chencuan'}
cc = OpenCC('s2t')
data = yaml.safe_load(open('data/translation/standalone_articles.yaml', encoding='utf-8'))
for a in data['others']:
    if a.get('id') in ids:
        for field in ('title', 'title_sub'):
            v = a.get(field, '')
            conv = cc.convert(v)
            if conv != v:
                print(a['id'], field)
                print('  now:', v)
                print('  s2t:', conv)
