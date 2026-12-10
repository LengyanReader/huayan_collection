# -*- coding: utf-8 -*-
"""Compare 點校本 (punctuated) with 四庫本 (no punctuation) per volume."""
import re
import sys
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding='utf-8')
SRC = 'sources/'

VAR = str.maketrans({'爲': '為', '於': '于', '説': '說', '衆': '眾', '敎': '教',
                     '髙': '高', '錄': '録', '旣': '既', '卽': '即', '羣': '群',
                     '脩': '修', '眞': '真', '虛': '虚', '內': '内', '戶': '户'})
PUNCT = re.compile(r'[\s\u3000，。、；：！？「」『』（）〈〉《》·．,.;:!?()\[\]"\'-—…]')


def norm(s):
    return PUNCT.sub('', s.translate(VAR))


for i in range(1, 18):
    a = norm(open(SRC + 'fL_%02d.txt' % i, encoding='utf-8').read())
    b = norm(open(SRC + 'fD_%02d.txt' % i, encoding='utf-8').read())
    c = norm(open(SRC + 'fS_%02d.txt' % i, encoding='utf-8').read())
    sm = SequenceMatcher(None, a, b, autojunk=False)
    r = sm.quick_ratio()
    ls = SequenceMatcher(None, a, c, autojunk=False).quick_ratio()
    print('%02d  四庫=%5d 點校=%5d 叢刊=%5d  四庫~點校=%.4f  四庫~叢刊=%.4f'
          % (i, len(a), len(b), len(c), r, ls))
