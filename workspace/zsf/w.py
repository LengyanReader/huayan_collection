# -*- coding: utf-8 -*-
"""打印快照中關鍵詞前後文：python w.py key 詞 key2 詞2 ..."""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
args = sys.argv[1:]
for i in range(0, len(args) - 1, 2):
    key, phrase = args[i], args[i + 1]
    t = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
    idx = t.find(phrase)
    print('#### %s | %s | idx=%d' % (key, phrase, idx))
    if idx < 0:
        print('   NOT FOUND')
        continue
    print(t[max(0, idx - 260):idx + 400])
    print()
