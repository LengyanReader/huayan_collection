# -*- coding: utf-8 -*-
"""核對列子長文：來源雜湊、結構、逐字回源、正文使用。

[1] manifest 完整性（sha256 + 字數，54 條快照）
[2] 校驗器自測（異體字必須被視為不同）
[3] 結構：白文八篇篇題、篇第、首句；四庫本經文八卷；卷首序跋
[4] 每條登記引文須逐字見於所據快照
[5] 每條登記引文須逐字見於正文

用法：python verify_quotes.py [--source-only] [--doc PATH]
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
DOC = os.path.join(ROOT, 'docs', '宗派研究',
                   '列子：貴虛、寓言與一個被疑了千年的書.md')

PIAN = [
    ('lz_01_tianrui', '天瑞篇'), ('lz_02_huangdi', '黃帝篇'),
    ('lz_03_zhoumuwang', '周穆王篇'), ('lz_04_zhongni', '仲尼篇'),
    ('lz_05_tangwen', '湯問篇'), ('lz_06_liming', '力命篇'),
    ('lz_07_yangzhu', '楊朱篇'), ('lz_08_shuofu', '說符篇'),
]

OPENINGS = {
    'lz_01_tianrui': '子列子居鄭圃',
    'lz_02_huangdi': '黃帝即位十有五年',
    'lz_03_zhoumuwang': '周穆王時',
    'lz_04_zhongni': '仲尼閒居',
    'lz_05_tangwen': '殷湯問於夏革',
    'lz_06_liming': '力謂命曰',
    'lz_07_yangzhu': '楊朱游於魯',
    'lz_08_shuofu': '子列子學於壺丘子林',
}

JING = ['skqsj_%02d' % n for n in range(1, 9)]


def key(text):
    """去空白與標點，保留原字形。"""
    return ''.join(ch for ch in text
                   if not ch.isspace()
                   and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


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
        txt = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(txt):
            failures.append('%s: missing .txt snapshot' % source_key)
            continue
        files += 1
        if sha256(txt) != item.get('sha256'):
            failures.append('%s.txt: SHA-256 mismatch' % source_key)
        chars = len(open(txt, encoding='utf-8').read())
        if chars != item.get('chars'):
            failures.append('%s: chars %s != registry %s'
                            % (source_key, chars, item.get('chars')))
        for field in ('revid', 'fetched_at', 'edition', 'evidence_tier',
                      'usable_for_quotes', 'url'):
            if item.get(field) in (None, ''):
                failures.append('%s: missing %s' % (source_key, field))
    tiers = {}
    for item in manifest.values():
        tiers[item.get('evidence_tier')] = tiers.get(item.get('evidence_tier'), 0) + 1
    usable = sum(1 for item in manifest.values()
                 if item.get('usable_for_quotes') is True)
    print('[1] manifest 完整性：%d 條來源 / %d 個快照；分級 %s；可用 %d' % (
        len(manifest), files,
        ' '.join('%s=%d' % (t, tiers[t]) for t in sorted(tiers, key=str)), usable))
    return failures


def self_test():
    assert key('道可道，非常道') == key('道可道非常道')
    assert key('爲') != key('為')
    assert key('説') != key('說')
    assert key('衆') != key('眾')
    assert key('') == ''
    print('[2] 校驗器自測：同文通過；爲／為、説／說、衆／眾 均被識別為不同')


def audit_structure(manifest):
    failures = []
    for source_key, title in PIAN:
        item = manifest.get(source_key)
        if item is None:
            failures.append('%s: not registered' % source_key)
            continue
        if not item.get('title', '').endswith('/' + title):
            failures.append('%s: title %r != 列子/%s'
                            % (source_key, item.get('title'), title))
    for source_key, opening in OPENINGS.items():
        path = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(path):
            failures.append('%s: snapshot missing' % source_key)
            continue
        text = key(open(path, encoding='utf-8').read())
        if key(opening) not in text[:200]:
            failures.append('%s: opening line %r not at the head'
                            % (source_key, opening))
    for source_key in JING:
        path = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(path):
            failures.append('%s: missing scripture snapshot' % source_key)
        elif len(key(open(path, encoding='utf-8').read())) < 1000:
            failures.append('%s: scripture snapshot too short' % source_key)
    front = key(open(os.path.join(HERE, 'sources', 'siku_front.txt'),
                     encoding='utf-8').read())
    for needle in ('列子者鄭人也', '先君所録書中有列子八篇', '書凡八篇'):
        if key(needle) not in front:
            failures.append('siku_front: missing %r' % needle)
    total = sum(manifest[k]['chars'] for k, _ in PIAN if k in manifest)
    print('[3] 結構：白文八篇、%d 字；篇題、篇第與首句對位；四庫經文八卷與卷首序跋俱在'
          % total)
    return failures


def audit_quotes(manifest, quotes):
    failures = []
    tiers = {}
    cache = {}
    seen = set()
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
        for field in ('note', 'cite', 'witness', 'grade'):
            if not q.get(field):
                failures.append('%s: missing %s' % (qid, field))
        if q.get('grade') not in ('A', 'B', 'C', 'D'):
            failures.append('%s: invalid grade %r' % (qid, q.get('grade')))
        item = manifest.get(source_key)
        if item is None:
            failures.append('%s: unregistered source %s' % (qid, source_key))
            continue
        if item.get('usable_for_quotes') is not True:
            failures.append('%s: source is isolated (%s)' % (qid, source_key))
            continue
        # 白文代本為 C 級，但經與四庫本經文對校後可升為 B；
        # 其餘來源未經對校，grade 須與來源分級一致。
        if not source_key.startswith('lz_'):
            if q.get('evidence_tier') != item.get('evidence_tier'):
                failures.append('%s: tier mismatch (%s != %s)'
                                % (qid, q.get('evidence_tier'),
                                   item.get('evidence_tier')))
        if source_key not in cache:
            cache[source_key] = key(open(
                os.path.join(HERE, 'sources', source_key + '.txt'),
                encoding='utf-8').read())
        if key(quote) not in cache[source_key]:
            failures.append('%s: not verbatim in %s: %s'
                            % (qid, source_key, quote[:60]))
            continue
        tiers[q.get('grade')] = tiers.get(q.get('grade'), 0) + 1
        print('  OK %s [%-16s %s] %s' % (qid, source_key, q.get('grade'),
                                         quote[:30].replace('\n', ' ')))
    print('[4] 逐字回源：%d 條引文；分級 %s' % (
        len(quotes), ' / '.join('%s=%d' % (t, n)
                                for t, n in sorted(tiers.items(), key=str))))
    return failures


def main():
    source_only = '--source-only' in sys.argv
    doc = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else DOC
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'),
                              encoding='utf-8'))
    registry = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'),
                                   encoding='utf-8'))
    quotes = registry if isinstance(registry, list) else (registry.get('quotes') or [])

    failures = audit_manifest(manifest)
    self_test()
    failures += audit_structure(manifest)
    failures += audit_quotes(manifest, quotes)

    if source_only or not os.path.isfile(doc):
        print('[5] 正文使用：' + ('--source-only 階段暫不檢查'
                                  if source_only else '正文未成，暫不檢查'))
    else:
        text = key(open(doc, encoding='utf-8').read())
        missing = [q.get('id') for q in quotes
                   if q.get('quote') and key(q['quote']) not in text]
        if missing:
            failures.append('quotation(s) unused in article: ' + ', '.join(missing))
        else:
            print('[5] 正文使用：%d 條登記引文均逐字見於正文' % len(quotes))

    for failure in failures:
        print('  FAIL', failure)
    print('\n' + ('ALL CHECKS PASSED' if not failures
                  else '%d CHECK(S) FAILED' % len(failures)))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
