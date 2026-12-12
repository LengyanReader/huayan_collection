# -*- coding: utf-8 -*-
import difflib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from audit_inline import parse_parts, chrs  # noqa


def main():
    only = set(int(x) for x in sys.argv[1:])
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    entries = parse_parts()
    for n, e in enumerate(entries, 1):
        if only and n not in only:
            continue
        key = e['key']
        raw = open(os.path.join(HERE, 'sources', key + '.txt'), encoding='utf-8').read()
        src = chrs(raw)
        segs = [chrs(s) for s in re.split(r'…+', e['quote']) if chrs(s)]
        pos = 0
        for s in segs:
            p = src.find(s, pos)
            if p >= 0:
                pos = p + len(s)
                continue
            # candidate window: search middle 8 chars
            mid = s[len(s) // 2:len(s) // 2 + 8]
            q = src.find(mid)
            if q < 0:
                q = src.find(s[:6])
            if q < 0:
                print('[%02d] %s %s NO CANDIDATE | %s' % (n, e['file'], key, s[:40]))
                break
            a = max(0, q - 60)
            b = min(len(src), q + len(s) + 60)
            win = src[a:b]
            sm = difflib.SequenceMatcher(None, s, win, autojunk=False)
            print('\n[%02d] %s %s' % (n, e['file'], key))
            print('  QUOTE:', s)
            print('  SRC  :', win)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('   %-7s quote[%d:%d]=%r  src[%d:%d]=%r'
                          % (tag, i1, i2, s[i1:i2], j1, j2, win[j1:j2]))
            break


if __name__ == '__main__':
    main()
