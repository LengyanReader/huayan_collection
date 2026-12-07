# -*- coding: utf-8 -*-
"""Audit source hashes and verify Zhuangzi quotations against local snapshots.

[1] manifest integrity (sha256 + char counts of every snapshot)
[2] verifier self-test (variant glyphs must be seen as different)
[3] structure check: 33 篇 present, titles/order correct, 內七篇 opening lines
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
DOC = os.path.join(ROOT, 'docs', '宗派研究', '莊子：逍遙、齊物與一個被註疏了兩千年的人.md')

PIAN = [
    ('zz_01_xiaoyao', '逍遙遊'), ('zz_02_qiwu', '齊物論'), ('zz_03_yangsheng', '養生主'),
    ('zz_04_renjianshi', '人間世'), ('zz_05_dechongfu', '德充符'), ('zz_06_dazongshi', '大宗師'),
    ('zz_07_yingdiwang', '應帝王'), ('zz_08_pianmu', '駢拇'), ('zz_09_mati', '馬蹄'),
    ('zz_10_quqie', '胠篋'), ('zz_11_zaiyou', '在宥'), ('zz_12_tiandi', '天地'),
    ('zz_13_tiandao', '天道'), ('zz_14_tianyun', '天運'), ('zz_15_keyi', '刻意'),
    ('zz_16_shanxing', '繕性'), ('zz_17_qiushui', '秋水'), ('zz_18_zhile', '至樂'),
    ('zz_19_dasheng', '達生'), ('zz_20_shanmu', '山木'), ('zz_21_tianzifang', '田子方'),
    ('zz_22_zhibeiyou', '知北遊'), ('zz_23_gengsangchu', '庚桑楚'), ('zz_24_xuwugui', '徐無鬼'),
    ('zz_25_zeyang', '則陽'), ('zz_26_waiwu', '外物'), ('zz_27_yuyan', '寓言'),
    ('zz_28_rangwang', '讓王'), ('zz_29_daozhi', '盜跖'), ('zz_30_shuojian', '說劍'),
    ('zz_31_yufu', '漁父'), ('zz_32_lieyukou', '列禦寇'), ('zz_33_tianxia', '天下'),
]

OPENINGS = {
    'zz_01_xiaoyao': '北冥有魚，其名爲鯤',
    'zz_02_qiwu': '南郭子綦隱几而坐',
    'zz_03_yangsheng': '吾生也有涯，而知也无涯',
    'zz_04_renjianshi': '顏回見仲尼，請行',
    'zz_05_dechongfu': '魯有介者王駘',
    'zz_06_dazongshi': '知天之所爲，知人之所爲者，至矣',
    'zz_07_yingdiwang': '齧缺問（道）於王倪',
}


def key(text):
    """Strip whitespace and punctuation; keep every ideograph as written."""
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
        txt = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(txt):
            failures.append('%s: missing .txt snapshot' % source_key)
            continue
        files += 1
        if sha256(txt) != item.get('sha256'):
            failures.append('%s.txt: SHA-256 mismatch' % source_key)
        chars = len(open(txt, encoding='utf-8').read())
        if chars != item.get('chars'):
            failures.append('%s: chars %s != registry %s' % (source_key, chars, item.get('chars')))
        for field in ('revid', 'fetched_at', 'edition', 'evidence_tier', 'usable_for_quotes', 'edition_note', 'url'):
            if item.get(field) in (None, ''):
                failures.append('%s: missing %s' % (source_key, field))
    tiers = {}
    for item in manifest.values():
        tiers[item.get('evidence_tier')] = tiers.get(item.get('evidence_tier'), 0) + 1
    usable = sum(1 for item in manifest.values() if item.get('usable_for_quotes') is True)
    print('[1] manifest 完整性：%d 條來源 / %d 個快照；分級 %s；可用 %d' % (
        len(manifest), files,
        ' '.join('%s=%d' % (t, tiers[t]) for t in sorted(tiers, key=str)), usable))
    return failures


def self_test():
    assert key('北冥有魚，其名爲鯤') == key('北冥有魚其名爲鯤')
    assert key('北冥有魚') != key('北冥有鱼')
    assert key('无名') != key('無名')
    assert key('爲') != key('為')
    assert key('') == ''
    print('[2] 校驗器自測：同文通過；鯤／鲲、无／無、爲／為 均被識別為不同')


def audit_structure(manifest):
    failures = []
    for source_key, title in PIAN:
        item = manifest.get(source_key)
        if item is None:
            failures.append('%s: not registered' % source_key)
            continue
        if item.get('title') != '莊子/' + title:
            failures.append('%s: title %r != 莊子/%s' % (source_key, item.get('title'), title))
    for source_key, opening in OPENINGS.items():
        path = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(path):
            failures.append('%s: snapshot missing' % source_key)
            continue
        text = key(open(path, encoding='utf-8').read())
        if key(opening) not in text[:200]:
            failures.append('%s: opening line %r not at the head' % (source_key, opening))
    inner = sum(manifest[k]['chars'] for k, _ in PIAN[:7] if k in manifest)
    outer = sum(manifest[k]['chars'] for k, _ in PIAN[7:] if k in manifest)
    print('[3] 結構：白文 %d 篇；內七篇 %d 字、外雜二十六篇 %d 字；內七篇篇題與首句均對位' % (
        len(PIAN), inner, outer))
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
            failures.append('%s: tier mismatch (%s != %s)' % (
                qid, q.get('evidence_tier'), item.get('evidence_tier')))
        if source_key not in cache:
            cache[source_key] = key(open(os.path.join(HERE, 'sources', source_key + '.txt'),
                                        encoding='utf-8').read())
        if key(quote) not in cache[source_key]:
            failures.append('%s: not verbatim in %s: %s' % (qid, source_key, quote[:60]))
            continue
        tiers[item.get('evidence_tier')] = tiers.get(item.get('evidence_tier'), 0) + 1
        print('  OK %s [%-6s %s] %s' % (qid, source_key, item.get('evidence_tier'),
                                        quote[:30].replace('\n', ' ')))
    print('[4] 逐字回源：%d 條引文；分級 %s' % (
        len(quotes), ' / '.join('%s=%d' % (t, n) for t, n in sorted(tiers.items(), key=str))))
    return failures


def main():
    source_only = '--source-only' in sys.argv
    doc = sys.argv[sys.argv.index('--doc') + 1] if '--doc' in sys.argv else DOC
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    registry = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    quotes = registry if isinstance(registry, list) else (registry.get('quotes') or [])

    failures = audit_manifest(manifest)
    self_test()
    failures += audit_structure(manifest)
    failures += audit_quotes(manifest, quotes)

    if source_only or not os.path.isfile(doc):
        print('[5] 正文使用：' + ('--source-only 階段暫不檢查' if source_only else '正文未成，暫不檢查'))
    else:
        text = key(open(doc, encoding='utf-8').read())
        missing = [q.get('id') for q in quotes if q.get('quote') and key(q['quote']) not in text]
        if missing:
            failures.append('quotation(s) unused in article: ' + ', '.join(missing))
        else:
            print('[5] 正文使用：%d 條登記引文均逐字見於正文' % len(quotes))

    for failure in failures:
        print('  FAIL', failure)
    print('\n' + ('ALL CHECKS PASSED' if not failures else '%d CHECK(S) FAILED' % len(failures)))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
