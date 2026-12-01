# -*- coding: utf-8 -*-
"""Locate a fragment in fetched sources; print exact context.

Usage:
  python find.py <key> <fragment>
  python find.py --all <fragment>
"""
import sys
import os
import re
import glob

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')


def norm(s):
    return re.sub(r'\s+', '', s)


def show(path, frag, width=80):
    t = open(path, encoding='utf-8').read()
    n = norm(t)
    f = norm(frag)
    i = n.find(f)
    if i < 0:
        return False
    print('--- %s' % os.path.basename(path))
    print(n[max(0, i - width): i + len(f) + width])
    return True


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return
    if sys.argv[1] == '--all':
        frag = sys.argv[2]
        hit = 0
        for p in sorted(glob.glob(os.path.join(SRC, '*.txt'))):
            if p.endswith('.wiki.txt'):
                continue
            if show(p, frag):
                hit += 1
        print('hits:', hit)
        return
    key, frag = sys.argv[1], sys.argv[2]
    p = os.path.join(SRC, key + '.txt')
    if not os.path.exists(p):
        print('no such source:', key)
        return
    if not show(p, frag):
        print('NOT FOUND in', key)


if __name__ == '__main__':
    main()
