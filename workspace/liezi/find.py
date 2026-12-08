# -*- coding: utf-8 -*-
"""Search a Liezi snapshot for a phrase and print the surrounding text.

Usage: python find.py KEY phrase [phrase2 ...]
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')

key = sys.argv[1]
text = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
for phrase in sys.argv[2:]:
    n = 0
    start = 0
    while True:
        i = text.find(phrase, start)
        if i < 0:
            break
        n += 1
        print('--- %r @%d #%d' % (phrase, i, n))
        print(text[max(0, i - 60):i + len(phrase) + 60].replace('\n', ' '))
        start = i + 1
    if n == 0:
        print('--- %r NOT FOUND' % phrase)
