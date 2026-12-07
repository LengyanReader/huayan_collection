# -*- coding: utf-8 -*-
"""Rename guoxiang_xu -> wangkaiyun_xu (the page is 王闓運's preface, not 郭象's)."""
import os
import sys
import json

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
MP = os.path.join(HERE, 'manifest.json')

for suf in ('.txt', '.wiki.txt'):
    os.replace(os.path.join(OUT, 'guoxiang_xu' + suf), os.path.join(OUT, 'wangkaiyun_xu' + suf))

man = json.load(open(MP, encoding='utf-8'))
man['wangkaiyun_xu'] = man.pop('guoxiang_xu')
man['wangkaiyun_xu']['edition'] = '王闓運《莊子注》序，湘綺樓文集卷三（清）'
man['wangkaiyun_xu']['edition_note'] = '原頁題「莊子注序」，作者王闓運；論莊老分合與歷代注家。'
json.dump(man, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('renamed; keys', len(man))
