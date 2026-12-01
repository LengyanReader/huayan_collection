# -*- coding: utf-8 -*-
"""Parse the Zhengtong Daozang catalogue snapshot and emit appendix tables.

Input : workspace/daozang/sources/zhengtong_daozang_catalog.txt
Output: workspace/daozang/out/catalog.json
        workspace/daozang/out/summary.json
        workspace/daozang/out/appendix_a.md

Line format in the snapshot (Wikisource digital surrogate):
    《書名》\t作者註\t卷數[（附註）]
Fields may be empty; some lines omit the tabs entirely.
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources', 'zhengtong_daozang_catalog.txt')
OUT = os.path.join(HERE, 'out')

DIG = {'零': 0, '〇': 0, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
       '六': 6, '七': 7, '八': 8, '九': 9}
NUM = '零〇一二三四五六七八九十百千兩'
JUAN_RE = re.compile(r'^\s*(?:存)?([' + NUM + r']+)卷')
ZERO_RE = re.compile(r'^\s*([0-9]+)\s*卷')


def cn2int(s):
    """Parse Chinese numerals up to thousands (e.g. 一百二十三, 六十)."""
    if not s:
        return 0
    section, num = 0, 0
    for ch in s:
        if ch in DIG:
            num = DIG[ch]
        elif ch == '十':
            section += (num if num else 1) * 10
            num = 0
        elif ch == '百':
            section += (num if num else 1) * 100
            num = 0
        elif ch == '千':
            section += (num if num else 1) * 1000
            num = 0
        elif ch == '兩':
            num = 2
        else:
            return 0
    return section + num


def parse_juan(field):
    """Return (juan, residual_note) for a trailing field."""
    f = field.strip()
    m = JUAN_RE.match(f)
    if m:
        return cn2int(m.group(1)), f[m.end():].strip(' 　（），、,')
    m = ZERO_RE.match(f)
    if m:
        return int(m.group(1)), f[m.end():].strip(' 　（），、,')
    return 0, f


def main():
    os.makedirs(OUT, exist_ok=True)
    bu, lei = '', ''
    rows = []
    for raw in open(SRC, encoding='utf-8'):
        line = raw.rstrip('\n').strip()
        if not line:
            continue
        if line.startswith('===') and line.endswith('==='):
            lei = line.strip('=').strip()
            if bu and lei.startswith(bu):
                lei = lei[len(bu):]
            continue
        if line.startswith('==') and line.endswith('=='):
            bu = line.strip('=').strip()
            lei = ''
            continue
        m = re.match(r'《([^》]+)》(.*)$', line)
        if not m:
            continue
        title, rest = m.group(1), m.group(2)
        fields = [x.strip() for x in rest.split('\t')]
        if len(fields) == 1:
            juan, extra = parse_juan(fields[0])
            author = ''
        else:
            juan, extra = parse_juan(fields[-1])
            author = '　'.join(x for x in fields[:-1] if x)
        note = '　'.join(x for x in (author, extra) if x)
        rows.append({'bu': bu, 'lei': lei, 'title': title,
                     'juan': juan, 'note': note})

    summary = {}
    for r in rows:
        d = summary.setdefault(r['bu'], {'titles': 0, 'juan': 0, 'lei': {}})
        d['titles'] += 1
        d['juan'] += r['juan']
        ld = d['lei'].setdefault(r['lei'], {'titles': 0, 'juan': 0})
        ld['titles'] += 1
        ld['juan'] += r['juan']

    json.dump(rows, open(os.path.join(OUT, 'catalog.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    json.dump(summary, open(os.path.join(OUT, 'summary.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    total_juan = sum(r['juan'] for r in rows)
    lines = [
        '> 依 `workspace/daozang/sources/zhengtong_daozang_catalog.txt`（維基文庫數字代本）逐條解析。'
        '共 %d 條、%d 卷；此數含「目錄」四條七卷，正文統計所用的 %d 種、%d 卷即此數減去目錄類。'
        '卷數為目錄所標，未逐卷核原書；「存若干卷」「一篇」「殘卷」等註記照錄，篇、籙不計卷。'
        % (len(rows), total_juan, len(rows) - summary.get('目錄', {}).get('titles', 0),
           total_juan - summary.get('目錄', {}).get('juan', 0)),
        '']
    for bu, d in summary.items():
        lines.append('### %s（%d 種 / %d 卷）' % (bu, d['titles'], d['juan']))
        lines.append('')
        for lei, ld in d['lei'].items():
            label = lei if lei else '不分類'
            lines.append('<details>')
            lines.append('<summary>%s · %s（%d 種 / %d 卷）</summary>'
                         % (bu, label, ld['titles'], ld['juan']))
            lines.append('')
            lines.append('| # | 書名 | 卷 | 作者／註記 |')
            lines.append('|---:|---|---:|---|')
            i = 0
            for r in rows:
                if r['bu'] == bu and r['lei'] == lei:
                    i += 1
                    lines.append('| %d | %s | %s | %s |'
                                 % (i, r['title'],
                                    r['juan'] if r['juan'] else '—',
                                    r['note'] or '—'))
            lines.append('')
            lines.append('</details>')
            lines.append('')
    open(os.path.join(OUT, 'appendix_a.md'), 'w', encoding='utf-8').write('\n'.join(lines))

    print('rows', len(rows), 'juan', total_juan)
    for bu, d in summary.items():
        print(bu, d['titles'], d['juan'])
    print('appendix_a.md bytes', os.path.getsize(os.path.join(OUT, 'appendix_a.md')))


if __name__ == '__main__':
    main()
