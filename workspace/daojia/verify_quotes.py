# -*- coding: utf-8 -*-
"""Verify Daoist article quotations against local source snapshots."""
import sys
import os
import re
import json
import hashlib
import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
DOC = os.path.join(ROOT, 'docs', '宗派研究', '道家溯源.md')
PUNCT = re.compile(r'[\s\u3000-\u303f\uff00-\uff65\u2018-\u201f\u2026\u2014\u00b6\u00b7]')


def key(s):
    return PUNCT.sub('', s)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    doc = DOC
    source_only = '--source-only' in sys.argv
    if '--doc' in sys.argv:
        doc = sys.argv[sys.argv.index('--doc') + 1]
    with open(os.path.join(HERE, 'manifest.json'), encoding='utf-8') as fh:
        manifest = json.load(fh)
    with open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8') as fh:
        reg = yaml.safe_load(fh)
    quotes = reg.get('quotes') or []

    bad = 0
    print('[0] 来源快照与哈希')
    for k, item in manifest.items():
        expected = item.get('sha256') or {}
        for name, digest in expected.items():
            path = os.path.join(HERE, 'sources', k + '.' + name)
            if not os.path.exists(path):
                print('  FAIL %-26s 缺快照 %s' % (k, name))
                bad += 1
            elif sha256(path) != digest:
                print('  FAIL %-26s 哈希不符 %s' % (k, name))
                bad += 1
            else:
                print('  OK   %-26s %s' % (k, name))
        if item.get('raw_sha256'):
            raw_path = os.path.join(HERE, item['raw_local_path'])
            if not os.path.exists(raw_path):
                print('  FAIL %-26s 缺原始页 %s' % (k, item['raw_local_path']))
                bad += 1
            elif sha256(raw_path) != item['raw_sha256']:
                print('  FAIL %-26s 原始页哈希不符' % k)
                bad += 1
            else:
                print('  OK   %-26s raw HTML' % k)
        if not item.get('url') and not item.get('local_path'):
            print('  FAIL %-26s 无来源定位' % k)
            bad += 1
        if item.get('usable_for_quotes') is False:
            print('  SKIP %-26s 已隔离：%s' % (k, item.get('content_status', '不可直引')))
    print('  可直引来源 %d；隔离来源 %d' % (
        sum(v.get('usable_for_quotes') is not False for v in manifest.values()),
        sum(v.get('usable_for_quotes') is False for v in manifest.values()),
    ))
    tiers = {}
    for value in manifest.values():
        if value.get('usable_for_quotes') is not False:
            tier = value.get('evidence_tier', 'MISSING')
            tiers[tier] = tiers.get(tier, 0) + 1
    print('  可直引层级 %s' % json.dumps(tiers, ensure_ascii=False, sort_keys=True))

    ids = [q.get('id') for q in quotes]
    if len(ids) != len(set(ids)):
        print('  FAIL 引文 id 重复')
        bad += 1
    for q in quotes:
        if not q.get('evidence_tier'):
            print('  FAIL %-4s 未标证据层' % q.get('id'))
            bad += 1

    print('\n[1] 逐条回源（%d 条）' % len(quotes))
    cache = {}
    for q in quotes:
        k = q['key']
        if k not in cache:
            path = os.path.join(HERE, 'sources', k + '.txt')
            cache[k] = key(open(path, encoding='utf-8').read()) if os.path.exists(path) else ''
        if k not in manifest:
            print('  FAIL %-4s 未登记来源 %s' % (q['id'], k))
            bad += 1
        elif manifest[k].get('usable_for_quotes') is False:
            print('  FAIL %-4s [%s] 引用了已隔离来源' % (q['id'], k))
            bad += 1
        elif q.get('evidence_tier') != manifest[k].get('evidence_tier'):
            print('  FAIL %-4s [%s] 引文与来源证据层不一致' % (q['id'], k))
            bad += 1
        elif key(q['text']) and key(q['text']) in cache[k]:
            print('  OK   %-4s [%s] %s' % (q['id'], k, q['text'][:36]))
        else:
            print('  FAIL %-4s [%s] %s' % (q['id'], k, q['text'][:36]))
            bad += 1

    if not source_only:
        if not os.path.exists(doc):
            print('\n[2] 正文不存在：%s' % doc)
            return 1
        text = open(doc, encoding='utf-8').read()
        print('\nDOC %s | %s chars' % (doc, f'{len(text):,}'))
        print('[2] 引文见于正文')
        miss = [q['id'] for q in quotes if key(q['text']) not in key(text)]
        if miss:
            print('  FAIL 正文未见: %s' % miss)
            bad += 1
        else:
            print('  OK   %d 条引文均见于正文' % len(quotes))

    print('\n' + ('ALL CHECKS PASSED' if bad == 0 else '%d CHECK(S) FAILED' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
