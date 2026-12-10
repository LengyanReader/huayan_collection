# -*- coding: utf-8 -*-
"""Re-clean saved .wiki.txt snapshots into .txt (offline) and refresh manifest chars."""
import glob
import json
import os
import sys

from clean import clean_wikitext

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
mpath = os.path.join(HERE, 'manifest.json')
man = json.load(open(mpath, encoding='utf-8'))

for wpath in sorted(glob.glob(os.path.join(OUT, '*.wiki.txt'))):
    key = os.path.basename(wpath).replace('.wiki.txt', '')
    wt = open(wpath, encoding='utf-8').read()
    txt = clean_wikitext(wt)
    open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8',
         newline='\n').write(txt)
    if key in man:
        man[key]['chars'] = len(txt)
    print('%-12s %6d chars' % (key, len(txt)))

json.dump(man, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('manifest updated:', len(man))
