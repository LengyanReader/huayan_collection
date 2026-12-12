# -*- coding: utf-8 -*-
"""Build quotes.yaml for the Zhang Sanfeng article by slicing exact spans.

每條規格（spec/*.txt，一行一條，以 | 分隔）：
    id | 快照鍵 | 起句 | 止句 | 按語 | 引用題名 | 模式 | 顯示文

起句、止句為快照中的逐字片段；引文自起句首字切至止句末字。
模式：
    空    顯示文即切片原文（預設）
    norm  切片夾有維基文庫校記，顯示文刪去校記；字元須與去校記後全等
    conv  快照為簡體無句讀，顯示文為繁體施讀；字元須與 zhconv 轉換後全等
    conv+norm 兩者兼有
顯示文只在 norm/conv 模式使用。
"""
import glob
import json
import os
import re
import sys

import yaml

try:
    import zhconv
except ImportError:
    zhconv = None

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
SPEC_DIR = os.path.join(HERE, 'spec')

NOTE_PATTERNS = [
    # 校記「『歲』上頭換作『山』，『歲』的異體字」→ 存本字「歲」
    (r'『([^』]{1,6})』上頭換作『[^』]{1,6}』，『[^』]{1,6}』的異體字', r'\1'),
    (r'『([^』]{1,6})』頭改為『[^』]{1,6}』，『[^』]{1,6}』的異體字', r'\1'),
    (r'（注）[^}]{0,120}\}\}', ''),
    (r'\{\{', ''),
    (r'\}\}', ''),
]


def flat(s):
    return re.sub(r'[\s\u200b]+', '', s)


def chrs(s):
    return re.sub(r'[^\u3400-\u9fff\uf900-\ufaff0-9A-Za-z]', '', s)


def strip_notes(s):
    for pat, rep in NOTE_PATTERNS:
        s = re.sub(pat, rep, s)
    return s


CONV_EXCEPTIONS = [
    # 人名「三丰」不從 zhconv 作「三豐」
    ('三豐', '三丰'),
    # 「南岩」為山名，不從 zhconv 作「南巖」
    ('南巖', '南岩'),
]


def load_specs():
    specs = []
    for path in sorted(glob.glob(os.path.join(SPEC_DIR, '*.txt'))):
        for lineno, line in enumerate(open(path, encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            parts = [p.strip() for p in line.split('|')]
            while len(parts) < 8:
                parts.append('')
            specs.append((os.path.basename(path), lineno, parts[:8]))
    return specs


def main():
    if not os.path.isdir(SPEC_DIR):
        sys.exit('no spec dir: ' + SPEC_DIR)
    stats = {}
    quotes = []
    errors = []
    for fname, lineno, (qid, key, start, stop, note, cite, mode, display) in load_specs():
        where = '%s:%d %s' % (fname, lineno, qid or '?')
        item = manifest_get(key)
        if not item:
            errors.append('%s: unknown key %r' % (where, key))
            continue
        path = os.path.join(SRC, key + '.txt')
        if not os.path.isfile(path):
            errors.append('%s: missing snapshot %r' % (where, key))
            continue
        text = open(path, encoding='utf-8').read()
        body = flat(text)
        s = body.find(flat(start))
        if s < 0:
            errors.append('%s: START not found: %s' % (where, start))
            continue
        e = body.find(flat(stop), s)
        if e < 0:
            errors.append('%s: STOP not found after start: %s' % (where, stop))
            continue
        e += len(flat(stop))
        raw = body[s:e]

        verify = ''
        quote = raw
        if mode:
            if not display:
                errors.append('%s: mode %s needs display text' % (where, mode))
                continue
            base = raw
            if 'norm' in mode:
                base = strip_notes(base)
            if 'conv' in mode:
                if zhconv is None:
                    errors.append('%s: zhconv missing' % where)
                    continue
                base = zhconv.convert(base, 'zh-hant')
                for a, b in CONV_EXCEPTIONS:
                    base = base.replace(a, b)
            if chrs(display) != chrs(base):
                errors.append('%s: display %d chars != %s base %d chars\n   DISP %s\n   BASE %s'
                              % (where, len(chrs(display)), mode, len(chrs(base)), chrs(display), chrs(base)))
                continue
            quote = display
            verify = raw
        if len(quote) > 340:
            errors.append('%s: quote %d chars > 340' % (where, len(quote)))
        if qid in [q['id'] for q in quotes]:
            errors.append('%s: duplicate id' % where)
            continue
        quotes.append({
            'id': qid,
            'key': key,
            'quote': quote,
            'verify': verify,
            'note': note,
            'cite': cite,
            'witness': item['edition'],
            'grade': item['evidence_tier'],
            'snapshot_revid': item['revid'],
            'chars': len(quote),
        })
        stats[key] = stats.get(key, 0) + 1

    if errors:
        print('ERRORS (%d):' % len(errors))
        for e in errors:
            print('  -', e)
        sys.exit(1)

    quotes.sort(key=lambda q: q['id'])
    out = os.path.join(HERE, 'quotes.yaml')
    with open(out, 'w', encoding='utf-8', newline='\n') as fh:
        yaml.safe_dump(quotes, fh, allow_unicode=True, sort_keys=False,
                       default_flow_style=False, width=1000)
    print('wrote %s: %d quotes from %d sources' % (out, len(quotes), len(stats)))
    for k in sorted(stats):
        print('  %-18s %d' % (k, stats[k]))
    longq = [q for q in quotes if len(q['quote']) > 340]
    if longq:
        print('WARN >340 chars: %s' % ' '.join('%s(%d)' % (q['id'], len(q['quote'])) for q in longq))


MANIFEST = None


def manifest_get(key):
    global MANIFEST
    if MANIFEST is None:
        MANIFEST = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    return MANIFEST.get(key)


if __name__ == '__main__':
    main()
