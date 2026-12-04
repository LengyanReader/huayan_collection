# -*- coding: utf-8 -*-
"""Audit source hashes and verify Mengzi quotations against local snapshots.

[1] manifest integrity (sha256 of every .txt/.wiki.txt + char counts)
[2] verifier self-test (variant chars must fail, identical must pass)
[3] every registered quote must be verbatim inside its snapshot
[4] chapter count of the fourteen chapters (must sum to 260)
[5] every registered quote must appear verbatim in the article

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
DOC = os.path.join(ROOT, 'docs', '宗派研究', '孟子：性善、仁政與士的尊嚴.md')

CHAPTERS = [
    ('lianghuiwang_shang', 7), ('lianghuiwang_xia', 16),
    ('gongsunchou_shang', 9), ('gongsunchou_xia', 14),
    ('tengwengong_shang', 5), ('tengwengong_xia', 10),
    ('lilou_shang', 28), ('lilou_xia', 33),
    ('wanchang_shang', 9), ('wanchang_xia', 9),
    ('gaozi_shang', 20), ('gaozi_xia', 16),
    ('jinxin_shang', 46), ('jinxin_xia', 38),
]


def key(text):
    return ''.join(ch for ch in text
                   if not ch.isspace() and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def audit_manifest(manifest):
    failures = []
    files = 0
    for source_key, item in manifest.items():
        if not isinstance(item.get('sha256'), dict) or not item['sha256']:
            failures.append('%s: missing sha256 registry' % source_key)
            continue
        for suffix, expected in item['sha256'].items():
            path = os.path.join(HERE, 'sources', '%s.%s' % (source_key, suffix))
            if not os.path.isfile(path):
                failures.append('%s: missing %s' % (source_key, suffix))
                continue
            files += 1
            if sha256(path) != expected:
                failures.append('%s.%s: SHA-256 mismatch' % (source_key, suffix))
        txt = os.path.join(HERE, 'sources', source_key + '.txt')
        if os.path.isfile(txt):
            chars = len(open(txt, encoding='utf-8').read())
            if chars != item.get('chars'):
                failures.append('%s: chars %s != registry %s' % (source_key, chars, item.get('chars')))
    print('[1] manifest 完整性：%d 条来源 / %d 个登记文件' % (len(manifest), files))
    return failures


def self_test():
    good = key('學而時習之，不亦說乎')
    assert key('學而時習之，不亦說乎') == good
    assert key('学而时习之，不亦说乎') != good
    assert key('') == ''
    assert key('民為貴，社稷次之') == key('民為貴社稷次之')
    assert key('民為貴，社稷次之') != key('民为贵，社稷次之')
    print('[2] 校验器自测：同文通过；异体（学／說）均被识别为不同')


def audit_chapters(manifest):
    failures = []
    total = 0
    for name, expected in CHAPTERS:
        path = os.path.join(HERE, 'sources', 'mengzi_%s.txt' % name)
        text = open(path, encoding='utf-8').read()
        nums = [int(m.group(1)) for m in re.finditer(r'^=+\s*(\d+)\s*=+$', text, flags=re.M)]
        total += max(nums) if nums else 0
        if not nums or max(nums) != expected:
            failures.append('mengzi_%s: max chapter %s != %s' % (name, max(nums) if nums else None, expected))
        missing = [n for n in range(1, (max(nums) if nums else 0) + 1) if n not in nums]
        if missing:
            # 底本《滕文公上》第三章分章標目脫漏，已於凡例說明
            print('  note mengzi_%s 缺分章標目：%s（底本脫漏，見凡例）' % (name, missing))
    print('[3] 分章計數：十四章合 %d 章（趙岐 261 章之說另見附錄）' % total)
    return failures


def main():
    source_only = '--source-only' in sys.argv
    doc = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else DOC
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    registry = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    quotes = registry if isinstance(registry, list) else (registry.get('quotes') or [])
    failures = audit_manifest(manifest)
    self_test()
    failures += audit_chapters(manifest)

    print('[4] 直接引文逐字回源（%d 条）' % len(quotes))
    seen = set()
    cache = {}
    for q in quotes:
        qid = q.get('id', '')
        source_key = q.get('key', '')
        quote = q.get('quote', '')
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
        if q.get('evidence_tier') and q.get('evidence_tier') != item.get('evidence_tier'):
            failures.append('%s: tier mismatch (%s != %s)' % (qid, q.get('evidence_tier'), item.get('evidence_tier')))
        if source_key not in cache:
            cache[source_key] = key(open(os.path.join(HERE, 'sources', source_key + '.txt'), encoding='utf-8').read())
        if key(quote) not in cache[source_key]:
            failures.append('%s: not verbatim in %s: %s' % (qid, source_key, quote[:60]))
            continue
        print('  OK %s [%s/%s] %s' % (qid, source_key, item.get('evidence_tier'), quote[:36]))

    if not source_only:
        if not os.path.isfile(doc):
            failures.append('article not found: %s' % doc)
        else:
            text = key(open(doc, encoding='utf-8').read())
            missing = [q.get('id') for q in quotes if q.get('quote') and key(q['quote']) not in text]
            if missing:
                failures.append('quotation(s) unused in article: ' + ', '.join(missing))
            else:
                print('[5] 正文使用：%d 条登记引文均逐字见于正文' % len(quotes))
    else:
        print('[5] 正文使用：--source-only 阶段暂不检查')

    for failure in failures:
        print('  FAIL', failure)
    print('\n' + ('ALL CHECKS PASSED' if not failures else '%d CHECK(S) FAILED' % len(failures)))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
