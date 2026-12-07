# -*- coding: utf-8 -*-
"""Diagnose failing SPECS: show real wording around fuzzy matches and end cores."""
import sys
import importlib.util
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding='utf-8')
spec = importlib.util.spec_from_file_location('mk', 'mkquotes.py')
mk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mk)


def best(text, needle, lo=0.45):
    sm = SequenceMatcher(None, text, needle, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    if not blocks:
        return -1, -1, 0.0
    cov = sum(b.size for b in blocks) / len(needle)
    return blocks[0].a, blocks[-1].a + blocks[-1].size, cov


for qid, k, start, end, note in mk.SPECS:
    text = open('sources/%s.txt' % k, encoding='utf-8').read()
    i, ie, m1 = mk.locate(text, start)
    j, je, m2 = mk.find_in(text, end, i if i >= 0 else 0) if i >= 0 else (-1, -1, 'na')
    ok = i >= 0 and j >= 0
    if ok and 'fuzzy' not in (m1, m2):
        continue
    print('%s %s [start=%s end=%s]' % (qid, k, m1, m2))
    if i < 0:
        ai, ae, cov = best(text, start)
        print('   start-ctx(%.2f): %r' % (cov, text[max(0, ai - 20):ae + 30] if ai >= 0 else ''))
    if j < 0:
        core = end[:3]
        pos = text.find(core)
        print('   end-core %r at %d: %r' % (core, pos, text[max(0, pos - 40):pos + 50] if pos >= 0 else 'NOT FOUND'))
    print()
