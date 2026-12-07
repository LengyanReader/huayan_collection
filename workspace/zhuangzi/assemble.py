# -*- coding: utf-8 -*-
"""Assemble the Zhuangzi article from section parts and the quote registry.

Placeholders of the form @@q001@@ are replaced with a blockquote containing the
verbatim registered quotation plus its citation.  The script also records which
section each quotation appears in and generates Appendix B.
"""
import glob
import os
import re
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PARTS = os.path.join(HERE, 'parts')
OUT = os.path.join(ROOT, 'docs', '宗派研究',
                   '莊子：逍遙、齊物與一個被註疏了兩千年的人.md')


def cite_of(q):
    return q['bib']


def blockquote(q):
    lines = q['quote'].split('\n')
    body = ['> ' + line if line.strip() else '>' for line in lines]
    tail = '（%s，%s）' % (q['cite'], q['grade'])
    if q.get('variant'):
        tail = '（%s，%s；%s）' % (q['cite'], q['grade'], q['variant'])
    body[-1] = body[-1] + tail
    return '\n'.join(body)


def main():
    quotes = {q['id']: q for q in yaml.safe_load(
        open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))}
    used = {}
    section = ''
    chunks = []
    for path in sorted(glob.glob(os.path.join(PARTS, 'p*.md'))):
        text = open(path, encoding='utf-8').read()
        out_lines = []
        for line in text.split('\n'):
            if line.startswith('## '):
                section = line[3:].strip()
                out_lines.append(line)
                continue
            if line.startswith('### '):
                section = line[4:].strip()
                out_lines.append(line)
                continue
            matches = re.findall(r'@@(q\d{3})@@', line)
            if not matches:
                out_lines.append(line)
                continue
            if line.strip() != ''.join('@@%s@@' % m for m in matches):
                raise SystemExit('placeholder must be alone on its line: %r' % line)
            for qid in matches:
                if qid not in quotes:
                    raise SystemExit('unknown quote id %s' % qid)
                if qid in used:
                    raise SystemExit('quote %s used twice' % qid)
                q = quotes[qid]
                used[qid] = section
                out_lines.append(blockquote(q))
        chunks.append('\n'.join(out_lines))

    missing = [qid for qid in quotes if qid not in used]
    if missing:
        raise SystemExit('unused quotes: ' + ', '.join(missing))

    rows = []
    for qid in sorted(quotes):
        q = quotes[qid]
        if q.get('vol'):
            volcol = '卷%s' % CN[q['vol']]
            if q.get('seg'):
                volcol += '・%s' % q['seg']
        elif q['key'] == 'chengxuanying_xu':
            volcol = '卷首・疏序'
        else:
            volcol = '－'
        rows.append('| %s | %s | %s | %d | %s |' % (
            cite_of(q), volcol, used[qid], len(q['quote']), q['grade']))
    table = ('| 版本・篇 | 卷・段校 | 所在節 | 字數 | 信度 |\n'
             '|---|---|---|---:|---|\n' + '\n'.join(rows))

    from collections import Counter
    c = Counter(q['grade'] for q in quotes.values())
    stat = '／'.join('%s %d' % (k, c[k]) for k in 'ABCD' if c[k])
    footer = ('\n\n**統計**：引文 %d 條，其中 A（影本親核）%d、B（定本錄文）%d、'
              'C（通行錄文）%d、D（轉引）%d。「段校」欄為該條引文按句讀切分後，'
              '能在道藏本《南華真經註疏》相應卷次中逐段找到的比例；因道藏本經文每句下'
              '即附郭象註，長句被註文隔斷，故比例不達 100%% 者，多因字形小異或跨註切分，'
              '非必異文〔待核〕。\n' % (len(quotes), c['A'], c['B'], c['C'], c['D']))

    doc = '\n'.join(chunks).replace('<!--APPB-->', table + footer)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(doc)
    cjk = len(re.findall(r'[\u4e00-\u9fff]', doc))
    print('wrote', OUT)
    print('quotes used', len(used), 'CJK', cjk, 'chars', len(doc), 'grades', stat)


CN = {}
_d = '〇一二三四五六七八九'
for _n in range(1, 36):
    if _n < 10:
        CN[_n] = _d[_n]
    elif _n == 10:
        CN[_n] = '十'
    elif _n < 20:
        CN[_n] = '十' + _d[_n % 10]
    else:
        CN[_n] = _d[_n // 10] + '十' + (_d[_n % 10] if _n % 10 else '')

if __name__ == '__main__':
    main()
