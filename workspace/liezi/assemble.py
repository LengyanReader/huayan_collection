# -*- coding: utf-8 -*-
"""組裝列子長文：把 parts/p*.md 的 @@qNNN@@ 佔位換成登記過的引文。

每個佔位必須獨佔一行；同一條引文只出現一次。附錄 B 由 quotes.yaml 與
各節使用位置生成。輸出至 docs/宗派研究/列子：貴虛、寓言與一個被疑了千年的書.md。
"""
import glob
import os
import re
import sys
from collections import Counter

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PARTS = os.path.join(HERE, 'parts')
OUT = os.path.join(ROOT, 'docs', '宗派研究',
                   '列子：貴虛、寓言與一個被疑了千年的書.md')

CN = '〇一二三四五六七八九十'


def cnnum(n):
    if n <= 10:
        return CN[n]
    if n < 20:
        return '十' + CN[n % 10]
    return CN[n // 10] + '十' + (CN[n % 10] if n % 10 else '')


def blockquote(q):
    lines = q['quote'].split('\n')
    body = ['> ' + line if line.strip() else '>' for line in lines]
    body[-1] = body[-1] + '（%s，%s）' % (q['cite'], q['grade'])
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
                    raise SystemExit('quote %s used twice (%s / %s)'
                                     % (qid, used[qid], section))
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
        vol = '卷%s' % cnnum(q['vol']) if q.get('vol') else '－'
        rows.append('| %s | %s | %s | %d | %s |' % (
            q['cite'], vol, used[qid], len(q['quote']), q['grade']))
    table = ('| 版本・篇 | 卷 | 所在節 | 字數 | 信度 |\n'
             '|---|---|---|---:|---|\n' + '\n'.join(rows))

    c = Counter(q['grade'] for q in quotes.values())
    stat = '、'.join('%s（%s）%d' % (
        k, {'A': '影本親核', 'B': '定本錄文', 'C': '通行錄文',
            'D': '轉引'}[k], c[k]) for k in 'ABCD')
    footer = ('\n\n**統計**：共 %d 條，其中 %s。每條引文均照所據錄文逐字過錄，'
              '並經去句讀、異體字正規化後與《四庫全書》本《列子》經文對校；'
              '相合記 B，有字面出入記 C，C 多為異文、譌字或轉錄差異，'
              '不代表引文可疑。本批未目驗影本，故無 A 級。\n'
              % (len(quotes), stat))

    doc = '\n'.join(chunks).replace('<!--APPB-->', table + footer)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(doc)
    cjk = len(re.findall(r'[\u4e00-\u9fff]', doc))
    figs = doc.count('<figure')
    tbls = len(re.findall(r'^\|.*\n\|---', doc, re.M))
    ens = doc.count('EN corresponding')
    print('wrote', OUT)
    print('quotes', len(used), 'CJK', cjk, 'figures', figs,
          'tables', tbls, 'EN', ens, 'grades', stat)


if __name__ == '__main__':
    main()
