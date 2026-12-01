# -*- coding: utf-8 -*-
"""Verify every direct quotation against its local source, and against the article.

Registry: quotes.yaml
  quotes:
    - id: q01
      src: workspace/daozang/sources/xxx.txt   # path relative to repo root
      text: 引文
      note: 出處

Matching rule: compare characters only — whitespace and punctuation are
stripped on both sides. Character forms are NOT normalised, so a quote must
reproduce the source's characters exactly.

Usage:
  python verify_quotes.py                # source + article
  python verify_quotes.py --source-only
  python verify_quotes.py --doc PATH
  python verify_quotes.py --list         # list 「…」 strings in the doc
"""
import json
import os
import re
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DOC = os.path.join(ROOT, 'docs', '道教研究', '道藏通考.md')

PUNCT = re.compile(r'[\s\u3000-\u303f\uff00-\uff65\u2018-\u201f\u2026\u2014\u00b7]')


def key(s):
    return PUNCT.sub('', s)


def main():
    doc = DOC
    source_only = '--source-only' in sys.argv
    if '--doc' in sys.argv:
        doc = sys.argv[sys.argv.index('--doc') + 1]
    reg = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    quotes = reg.get('quotes') or []
    text = '' if source_only else open(doc, encoding='utf-8').read()

    if '--list' in sys.argv:
        for i, m in enumerate(re.findall(r'「([^」]{6,})」', text), 1):
            print('%02d\t%s' % (i, m))
        return 0

    if not source_only:
        print('DOC %s | %s chars' % (doc, f'{len(text):,}'))

    print('\n[1] 逐条回源（%d 条）' % len(quotes))
    bad = 0
    cache = {}
    for q in quotes:
        p = os.path.join(ROOT, q['src'])
        if p not in cache:
            cache[p] = key(open(p, encoding='utf-8').read()) if os.path.exists(p) else ''
        if not os.path.exists(p):
            print('  FAIL %-4s 源文件不存在 %s' % (q['id'], q['src']))
            bad += 1
            continue
        if key(q['text']) and key(q['text']) in cache[p]:
            print('  OK   %-4s %s' % (q['id'], q['text'][:34]))
        else:
            print('  FAIL %-4s %s' % (q['id'], q['text'][:34]))
            bad += 1

    if not source_only:
        print('\n[2] 引文见于正文')
        miss = []
        for q in quotes:
            if key(q['text']) not in key(text):
                miss.append(q['id'])
        if miss:
            print('  FAIL 正文未见: %s' % miss)
            bad += 1
        else:
            print('  OK   %d 条引文均见于正文' % len(quotes))

    print('\n' + ('ALL CHECKS PASSED' if bad == 0 else '%d CHECK(S) FAILED' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
