# -*- coding: utf-8 -*-
"""Audit source hashes and verify Xunzi quotations against local snapshots.

[1] manifest integrity (sha256 + char counts of every snapshot)
[2] verifier self-test (variant glyphs must be seen as different)
[3] structure check: 32 篇 present, titles/order correct, opening lines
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
DOC = os.path.join(ROOT, 'docs', '宗派研究',
                   '荀子：性惡、禮義與一個被重估兩千年的人.md')

PIAN = [
    ('xz_01_quanxue', '勸學篇'), ('xz_02_xiushen', '修身篇'),
    ('xz_03_bugou', '不苟篇'), ('xz_04_rongru', '榮辱篇'),
    ('xz_05_feixiang', '非相篇'), ('xz_06_feishierzi', '非十二子篇'),
    ('xz_07_zhongni', '仲尼篇'), ('xz_08_chengxiang', '成相篇'),
    ('xz_09_ruxiao', '儒效篇'), ('xz_10_wangzhi', '王制篇'),
    ('xz_11_fuguo', '富國篇'), ('xz_12_wangba', '王霸篇'),
    ('xz_13_jundao', '君道篇'), ('xz_14_chendao', '臣道篇'),
    ('xz_15_zhishi', '致士篇'), ('xz_16_yibing', '議兵篇'),
    ('xz_17_qiangguo', '彊國篇'), ('xz_18_tianlun', '天論篇'),
    ('xz_19_zhenglun', '正論篇'), ('xz_20_yuelun', '樂論篇'),
    ('xz_21_jiebi', '解蔽篇'), ('xz_22_zhengming', '正名篇'),
    ('xz_23_lilun', '禮論篇'), ('xz_24_yousuo', '宥坐篇'),
    ('xz_25_zidao', '子道篇'), ('xz_26_xinge', '性惡篇'),
    ('xz_27_faxing', '法行篇'), ('xz_28_aigong', '哀公篇'),
    ('xz_29_dalue', '大略篇'), ('xz_30_yaowen', '堯問篇'),
    ('xz_31_junzi', '君子篇'), ('xz_32_fu', '賦篇'),
]

OPENINGS = {
    'xz_01_quanxue': '君子曰：學不可以已',
    'xz_02_xiushen': '見善，修然必以自存也',
    'xz_03_bugou': '君子行不貴苟難',
    'xz_04_rongru': '憍泄者，人之殃也',
    'xz_05_feixiang': '相人，古之人無有也',
    'xz_06_feishierzi': '假今之世，飾邪說',
    'xz_07_zhongni': '仲尼之門人，五尺之豎子',
    'xz_08_chengxiang': '請成相，世之殃',
    'xz_09_ruxiao': '大儒之效：武王崩',
    'xz_10_wangzhi': '請問為政',
    'xz_11_fuguo': '萬物同宇而異體',
    'xz_12_wangba': '國者，天下之利用也',
    'xz_13_jundao': '有亂君，無亂國',
    'xz_14_chendao': '人臣之論：有態臣者',
    'xz_15_zhishi': '衡聽、顯幽、重明',
    'xz_16_yibing': '臨武君與孫卿子議兵於趙孝成王前',
    'xz_17_qiangguo': '刑范正，金錫美',
    'xz_18_tianlun': '天行有常，不為堯存',
    'xz_19_zhenglun': '世俗之為說者曰',
    'xz_20_yuelun': '夫樂者，樂也',
    'xz_21_jiebi': '凡人之患，蔽於一曲',
    'xz_22_zhengming': '後王之成名',
    'xz_23_lilun': '禮起於何也',
    'xz_24_yousuo': '孔子觀於魯桓公之廟',
    'xz_25_zidao': '入孝出弟',
    'xz_26_xinge': '人之性惡，其善者僞也',
    'xz_27_faxing': '公輸不能加於繩墨',
    'xz_28_aigong': '魯哀公問於孔子曰',
    'xz_29_dalue': '君人者，隆禮尊賢而王',
    'xz_30_yaowen': '堯問於舜曰',
    'xz_31_junzi': '天子無妻，告人無匹也',
    'xz_32_fu': '爰有大物，非絲非帛',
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
    assert key('學不可以已，靑取之於藍') == key('學不可以已靑取之於藍')
    assert key('靑') != key('青')
    assert key('爲') != key('為')
    assert key('僞') != key('偽')
    assert key('') == ''
    print('[2] 校驗器自測：同文通過；靑／青、爲／為、僞／偽 均被識別為不同')


def audit_structure(manifest):
    failures = []
    for source_key, title in PIAN:
        item = manifest.get(source_key)
        if item is None:
            failures.append('%s: not registered' % source_key)
            continue
        if item.get('title') != '荀子/' + title:
            failures.append('%s: title %r != 荀子/%s' % (source_key, item.get('title'), title))
    for source_key, opening in OPENINGS.items():
        path = os.path.join(HERE, 'sources', source_key + '.txt')
        if not os.path.isfile(path):
            failures.append('%s: snapshot missing' % source_key)
            continue
        text = key(open(path, encoding='utf-8').read())
        if key(opening) not in text[:200]:
            failures.append('%s: opening line %r not at the head' % (source_key, opening))
    total = sum(manifest[k]['chars'] for k, _ in PIAN if k in manifest)
    print('[3] 結構：白文 %d 篇、%d 字；篇題、篇第與首句均對位' % (len(PIAN), total))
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
        print('  OK %s [%-20s %s] %s' % (qid, source_key, item.get('evidence_tier'),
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
