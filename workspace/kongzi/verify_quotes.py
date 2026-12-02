# -*- coding: utf-8 -*-
"""Audit source hashes and verify Kongzi quotations against local snapshots.

[1] manifest integrity (sha256 of every .txt/.wiki.txt + char counts)
[2] verifier self-test (variant chars must fail, identical must pass)
[3] every registered quote must be verbatim inside its snapshot
[4] every registered quote must appear verbatim in the article

Usage: python verify_quotes.py [--source-only] [--doc PATH]
"""
import hashlib
import json
import os
import re
import sys
import unicodedata

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DOC = os.path.join(ROOT, 'docs', '宗派研究', '孔子：史料、觀念與後世形象.md')


def key(text):
    return ''.join(ch for ch in text if not ch.isspace() and not unicodedata.category(ch).startswith(('P', 'Z')))


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def audit_manifest(manifest):
    failures = []
    files = 0
    for source_key, item in manifest.items():
        if not isinstance(item.get('sha256'), dict):
            failures.append('%s: missing sha256 registry' % source_key)
            continue
        for suffix, expected in item['sha256'].items():
            path = os.path.join(HERE, 'sources', '%s.%s' % (source_key, suffix))
            if not os.path.isfile(path):
                failures.append('%s: missing %s' % (source_key, suffix))
                continue
            actual = sha256(path)
            files += 1
            if actual != expected:
                failures.append('%s.%s: SHA-256 mismatch' % (source_key, suffix))
        txt = os.path.join(HERE, 'sources', source_key + '.txt')
        if os.path.isfile(txt):
            chars = len(open(txt, encoding='utf-8').read())
            if chars != item.get('chars'):
                failures.append('%s: chars %s != registry %s' % (source_key, chars, item.get('chars')))
    print('[1] manifest 完整性：%d 条来源 / %d 个登记文件' % (len(manifest), files))
    for failure in failures:
        print('  FAIL', failure)
    return failures


def self_test():
    good = key('學而時習之，不亦說乎')
    assert key('學而時習之，不亦說乎') == good
    assert key('学而时习之，不亦说乎') != good
    assert key('') == ''
    assert key('a—b') == 'ab'
    print('[2] 校验器自测：已知-good 通过；异体与已知-bad 均被识别')


def main():
    source_only = '--source-only' in sys.argv
    doc = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else DOC
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    registry = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    quotes = registry.get('quotes') or []
    failures = audit_manifest(manifest)
    self_test()
    print('[3] 直接引文逐字回源（%d 条）' % len(quotes))
    seen = set()
    cache = {}
    for q in quotes:
        qid = q.get('id', '')
        source_key = q.get('key', '')
        quote = q.get('text', '')
        if not re.fullmatch(r'q\d{3}', qid):
            failures.append('%s: invalid id' % qid)
        if qid in seen:
            failures.append('%s: duplicate id' % qid)
        seen.add(qid)
        if not key(quote):
            failures.append('%s: empty quotation' % qid)
            continue
        if not q.get('note'):
            failures.append('%s: missing note' % qid)
        item = manifest.get(source_key)
        if item is None:
            failures.append('%s: unregistered source %s' % (qid, source_key))
            continue
        if item.get('usable_for_quotes') is not True:
            failures.append('%s: source is isolated (%s)' % (qid, source_key))
            continue
        if q.get('evidence_tier') != item.get('evidence_tier'):
            failures.append('%s: tier mismatch (%s != %s)' % (qid, q.get('evidence_tier'), item.get('evidence_tier')))
        if source_key not in cache:
            cache[source_key] = key(open(os.path.join(HERE, 'sources', source_key + '.txt'), encoding='utf-8').read())
        if key(quote) not in cache[source_key]:
            failures.append('%s: not verbatim in %s: %s' % (qid, source_key, quote[:60]))
            continue
        print('  OK %s [%s/%s] %s' % (qid, source_key, item.get('evidence_tier'), quote[:40]))
    if not source_only:
        if not os.path.isfile(doc):
            failures.append('article not found: %s' % doc)
        else:
            text = key(open(doc, encoding='utf-8').read())
            missing = [q.get('id') for q in quotes if q.get('text') and key(q['text']) not in text]
            if missing:
                failures.append('quotation(s) unused in article: ' + ', '.join(missing))
            else:
                print('[4] 正文使用：%d 条登记引文均逐字见于正文' % len(quotes))
    else:
        print('[4] 正文使用：--source-only 阶段暂不检查')
    for failure in failures:
        print('  FAIL', failure)
    print('\n' + ('ALL CHECKS PASSED' if not failures else '%d CHECK(S) FAILED' % len(failures)))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
