# -*- coding: utf-8 -*-
"""核對陳摶長文：來源完整性、逐字回源、正文使用。

[1] manifest 完整性（字數、必要欄位）
[2] 每條登記引文之字序須見於所據快照（比對時去標點與空白；省略號分段）
[3] 每條登記引文字段齊備、編號唯一、分級合法
[4] 每條登記引文須逐字見於正文
[5] 正文結構：節數、圖數、EN 段數、引文佔位殘留

用法：python verify_quotes.py [--source-only] [--doc PATH]
"""
import json
import os
import re
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DOC = os.path.join(ROOT, 'docs', '宗派研究',
                   '陳摶：睡仙、圖書易學與一個被層層追認的隱士.md')


def flat(text):
    return re.sub(r'[\s\u200b]+', '', text)


def chrs(text):
    """只留漢字與英數字，去標點與空白，用於字序比對。"""
    return re.sub(r'[^\u3400-\u9fff\uf900-\ufaff0-9A-Za-z]', '', text)


def audit_manifest(manifest):
    bad = []
    files = 0
    for key, item in manifest.items():
        path = os.path.join(HERE, 'sources', key + '.txt')
        if not os.path.isfile(path):
            if item.get('usable_for_quotes'):
                bad.append('%s: missing snapshot' % key)
            continue
        files += 1
        n = len(open(path, encoding='utf-8').read())
        if n != item.get('chars'):
            bad.append('%s: chars %s != %s' % (key, n, item.get('chars')))
        for field in ('revid', 'fetched_at', 'edition', 'evidence_tier', 'url'):
            if item.get(field) in (None, ''):
                bad.append('%s: missing %s' % (key, field))
    tiers = {}
    for item in manifest.values():
        t = item.get('evidence_tier')
        tiers[t] = tiers.get(t, 0) + 1
    usable = sum(1 for i in manifest.values() if i.get('usable_for_quotes') is True)
    print('[1] manifest：%d 條 / %d 快照；分級 %s；可引 %d'
          % (len(manifest), files,
             ' '.join('%s=%d' % (k, tiers[k]) for k in sorted(tiers)), usable))
    return bad


def audit_quotes(manifest, quotes):
    bad = []
    seen = set()
    tiers = {}
    for q in quotes:
        qid = q['id']
        if not re.fullmatch(r'q\d{3}', qid):
            bad.append('%s: bad id' % qid)
        if qid in seen:
            bad.append('%s: duplicate id' % qid)
        seen.add(qid)
        for f in ('key', 'quote', 'cite', 'grade'):
            if not q.get(f):
                bad.append('%s: missing %s' % (qid, f))
        if q.get('grade') not in ('A', 'B', 'C', 'D'):
            bad.append('%s: bad grade %r' % (qid, q.get('grade')))
        item = manifest.get(q['key'])
        if not item:
            bad.append('%s: unregistered source %s' % (qid, q['key']))
            continue
        path = os.path.join(HERE, 'sources', q['key'] + '.txt')
        if not os.path.isfile(path):
            bad.append('%s: missing snapshot %s' % (qid, q['key']))
            continue
        src = chrs(open(path, encoding='utf-8').read())
        probe = q.get('verify') or q['quote']
        segs = [chrs(s) for s in re.split(r'…+', probe) if chrs(s)]
        pos = 0
        ok = True
        for s in segs:
            p = src.find(s, pos)
            if p < 0:
                bad.append('%s: NOT IN SOURCE %s' % (qid, q['key']))
                ok = False
                break
            pos = p + len(s)
        if q['snapshot_revid'] != item.get('revid'):
            bad.append('%s: revid drift (snapshot updated since mkquotes?)' % qid)
        for forbidden in ('{{', '}}', '[[', ']]', '&nbsp;', '□'):
            if forbidden in q['quote']:
                bad.append('%s: residue %r' % (qid, forbidden))
        tiers[q['grade']] = tiers.get(q['grade'], 0) + 1
    print('[2] 引文回源：%d 條，字序見於所據快照；分級 %s'
          % (len(quotes), ' '.join('%s=%d' % (k, tiers[k]) for k in sorted(tiers))))
    return bad


def audit_doc(quotes, doc_path):
    bad = []
    if not os.path.isfile(doc_path):
        return ['doc missing: ' + doc_path]
    doc = open(doc_path, encoding='utf-8').read()
    body = flat(doc)
    for q in quotes:
        if flat(q['quote']) not in body:
            bad.append('%s: NOT IN DOC' % q['id'])
    left = re.findall(r'@@q\d{3}@@', doc)
    if left:
        bad.append('unresolved placeholders: %s' % ' '.join(left))
    sections = len(re.findall(r'^## ', doc, re.M))
    figs = doc.count('<figure')
    ens = doc.count('EN corresponding')
    tables = len(re.findall(r'^\|.*\n\|---', doc, re.M))
    cjk = len(re.findall(r'[\u4e00-\u9fff]', doc))
    print('[4] 正文：%d 節、%d 圖、%d 表、%d EN 段；CJK %d'
          % (sections, figs, tables, ens, cjk))
    return bad


def main():
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    quotes = yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))
    doc_path = DOC
    if '--doc' in sys.argv:
        doc_path = sys.argv[sys.argv.index('--doc') + 1]
    bad = []
    bad += audit_manifest(manifest)
    bad += audit_quotes(manifest, quotes)
    if not bad:
        print('[3] 欄位與編號：%d 條，唯一、齊備' % len(quotes))
    if '--source-only' not in sys.argv:
        bad += audit_doc(quotes, doc_path)
    if bad:
        print('\nFAILURES (%d)' % len(bad))
        for b in bad:
            print('  -', b)
        sys.exit(1)
    print('\nOK 全部通過')


if __name__ == '__main__':
    main()
