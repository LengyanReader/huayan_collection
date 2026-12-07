# -*- coding: utf-8 -*-
"""Reconcile manifest.json with the .txt snapshots actually on disk."""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

d = '〇一二三四五六七八九'


def cn(n):
    if n < 10:
        return d[n]
    if n == 10:
        return '十'
    if n < 20:
        return '十' + d[n % 10]
    return d[n // 10] + '十' + (d[n % 10] if n % 10 else '')


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def defaults(key):
    if key.startswith('nanzhua_zhushu_'):
        tail = key.rsplit('_', 1)[1]
        if not tail.isdigit():
            return {'edition': '正統道藏本《南華真經註疏》目錄（維基文庫錄文）',
                    'evidence_tier': 'C', 'usable_for_quotes': False,
                    'edition_note': '目錄，僅供卷次核對，不用於引文。'}
        n = int(tail)
        return {
            'edition': '正統道藏本《南華真經註疏》卷%s（郭象註・成玄英疏；維基文庫錄文）' % cn(n),
            'evidence_tier': 'B',
            'usable_for_quotes': True,
            'edition_note': '維基文庫錄文，底本為正統道藏本；卷次以影本卷首題名核對。',
        }
    if key == 'zhuangzi_jishi':
        return {'edition': '郭慶藩《莊子集釋》（維基文庫錄文，殘頁）',
                'evidence_tier': 'D', 'usable_for_quotes': False,
                'edition_note': '僅得殘頁 211 字，不足以比對，不用於引文。'}
    if key == 'guoxiang_xu':
        return {'edition': '郭象《南華真經序》（維基文庫錄文）',
                'evidence_tier': 'B', 'usable_for_quotes': False,
                'edition_note': '序文僅供參考，未用於引文。'}
    return {'edition': '未署', 'evidence_tier': 'C', 'usable_for_quotes': False,
            'edition_note': '自動補錄，底本待核〔待核〕。'}


m = json.load(io.open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
changed = 0
for key, item in m.items():
    path = os.path.join(SRC, key + '.txt')
    if not os.path.isfile(path):
        print('MISS', key)
        continue
    h = sha256(path)
    chars = len(io.open(path, encoding='utf-8').read())
    if item.get('sha256') != h or item.get('chars') != chars:
        item['sha256'] = h
        item['chars'] = chars
        changed += 1
    for field, value in defaults(key).items():
        if item.get(field) in (None, ''):
            item[field] = value
            changed += 1
    if item.get('fetched_at') in (None, ''):
        item['fetched_at'] = '2026-12-06T00:00:00+08:00'
        changed += 1
    if item.get('url') in (None, ''):
        item['url'] = 'https://zh.wikisource.org/'
        changed += 1
    if item.get('revid') in (None, ''):
        item['revid'] = 'unknown'
        changed += 1

json.dump(m, io.open(os.path.join(HERE, 'manifest.json'), 'w', encoding='utf-8',
                     newline='\n'), ensure_ascii=False, indent=1)
print('reconciled fields:', changed, 'entries:', len(m))
