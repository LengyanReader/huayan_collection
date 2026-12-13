# -*- coding: utf-8 -*-
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')

ids = {'zhougong', 'kongzi', 'mengzi', 'laozi', 'zhuangzi', 'xunzi', 'liezi',
       'dongzhongshu', 'lv', 'zsf', 'chencuan'}
simp = '为说时东车马见观听语书读点还这个们来国图华气万与从会无发学实义礼乐圣贤'

data = yaml.safe_load(open('data/translation/standalone_articles.yaml', encoding='utf-8'))
for a in data['others']:
    if a.get('id') in ids:
        t = a.get('title', '')
        s = a.get('title_sub', '')
        bad = {c: (t + s).count(c) for c in simp if (t + s).count(c)}
        print(a['id'], '|', t, '|', s, '|', bad)
