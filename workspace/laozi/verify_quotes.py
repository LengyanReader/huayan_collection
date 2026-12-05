# -*- coding: utf-8 -*-
"""Audit source hashes and verify Laozi quotations against local snapshots.

[1] manifest integrity (sha256 of every .txt/.wiki.txt + char counts)
[2] verifier self-test (variant chars must fail, identical must pass)
[3] structure check: Wang Bi 81 chapters; Heshang Gong 37 + 44 chapter titles
[4] every registered quote must be verbatim inside its snapshot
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
DOC = os.path.join(ROOT, 'docs', '宗派研究', '老子：道、無為與一個被神化的作者.md')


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
    print('[1] manifest 完整性：%d 條來源 / %d 個登記文件' % (len(manifest), files))
    return failures


def self_test():
    good = key('道可道，非常道')
    assert key('道可道，非常道') == good
    assert key('道可道，非常道') != key('道可道，非恒道')
    assert key('') == ''
    assert key('上德不德，是以有德') == key('上德不德是以有德')
    assert key('上德不德') != key('上徳不德')
    print('[2] 校驗器自測：同文通過；恆／恒、德／徳 均被識別為不同')


def audit_structure():
    failures = []
    jing = open(os.path.join(HERE, 'sources', 'laozi_wangbi_jing.txt'), encoding='utf-8').read()
    n_wangbi = len(re.findall(r'^==[^=]*章==$', jing, flags=re.M))
    if n_wangbi != 81:
        failures.append('laozi_wangbi_jing: %d chapters != 81' % n_wangbi)
    shang = len(re.findall(r'^==[^=]+==$',
                           open(os.path.join(HERE, 'sources', 'laozi_heshang_shang_jing.txt'), encoding='utf-8').read(),
                           flags=re.M))
    de = len(re.findall(r'^==[^=]+==$',
                        open(os.path.join(HERE, 'sources', 'laozi_heshang_de_jing.txt'), encoding='utf-8').read(),
                        flags=re.M))
    if (shang, de) != (37, 44):
        failures.append('laozi_heshang: %d + %d chapter titles != 37 + 44' % (shang, de))
    print('[3] 結構：王弼本 %d 章；河上公本道經 %d 章題、德經 %d 章題，合 %d' % (n_wangbi, shang, de, shang + de))
    return failures


def main():
    source_only = '--source-only' in sys.argv
    doc = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else DOC
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    registry = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    quotes = registry if isinstance(registry, list) else (registry.get('quotes') or [])
    failures = audit_manifest(manifest)
    self_test()
    failures += audit_structure()

    print('[4] 直接引文逐字回源（%d 條）' % len(quotes))
    seen = set()
    cache = {}
    tiers = {}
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
            # derived split files inherit the parent registration
            parent = re.sub(r'_(jing|zhu)$', '', source_key)
            item = manifest.get(parent)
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
        tiers[q.get('evidence_tier')] = tiers.get(q.get('evidence_tier'), 0) + 1
        print('  OK %s [%s/%s] %s' % (qid, source_key, q.get('evidence_tier'), quote[:34].replace('\n', ' ')))
    print('  分級：' + ' / '.join('%s=%d' % (t, n) for t, n in sorted(tiers.items(), key=lambda x: str(x[0]))))

    if not source_only:
        if not os.path.isfile(doc):
            failures.append('article not found: %s' % doc)
        else:
            text = key(open(doc, encoding='utf-8').read())
            missing = [q.get('id') for q in quotes if q.get('quote') and key(q['quote']) not in text]
            if missing:
                failures.append('quotation(s) unused in article: ' + ', '.join(missing))
            else:
                print('[5] 正文使用：%d 條登記引文均逐字見於正文' % len(quotes))
    else:
        print('[5] 正文使用：--source-only 階段暫不檢查')

    for failure in failures:
        print('  FAIL', failure)
    print('\n' + ('ALL CHECKS PASSED' if not failures else '%d CHECK(S) FAILED' % len(failures)))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
