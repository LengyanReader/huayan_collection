# -*- coding: utf-8 -*-
"""組裝張三豐長文：把 parts/p*.md 的 @@qNNN@@ 佔位換成登記過的引文。

每個佔位必須獨佔一行；同一條引文只出現一次。附錄 B 由 quotes.yaml 與
各節使用位置生成，按編號排列，列「版本・篇｜所在節｜字數｜信度」。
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
                   '張三豐：邋遢、隱仙與一個被四次追認的道士.md')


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
                section = line[3:].strip()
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
        rows.append('| %s | %s | %s | %d | %s |' % (
            qid, q['cite'], used[qid], len(q['quote']), q['grade']))
    table = ('| 編號 | 版本・篇 | 所在節 | 字數 | 信度 |\n'
             '|---|---|---|---:|---|\n' + '\n'.join(rows))

    c = Counter(q['grade'] for q in quotes.values())
    stat = '、'.join('%s（%s）%d' % (
        k, {'A': '影本親核', 'B': '定本錄文', 'C': '通行錄文',
            'D': '轉引'}[k], c[k]) for k in 'ABCD' if c[k])
    footer = ('\n\n**統計**：共 %d 條，其中 %s。每條引文均自所據快照逐字切出，'
              '去行內換行後比對，字序相合；標點依文意施讀，不增減一字。'
              'B 為《明史》武英殿本、崇禎刻本《名山藏》、《張三丰先生全集》'
              '清刻本、《正統道藏》本等定本之錄文；C 為《太極拳經》'
              '《太極拳小序》等晚出通行本之錄文。'
              '《名山藏》卷一百三之維基文庫錄文為簡體、無句讀，'
              '引文之字經繁簡轉換並施句讀，字序仍一一可對；'
              '底本夾有維基文庫校記（如「『歲』頭改為『山』」一類字形校語、'
              '行內「（注）……}}」）者，顯示文刪去校記而存本字，'
              '原錄文俱見 `workspace/zsf/sources/`。此類經校記刪存或繁簡轉換者共 %d 條。'
              '本批未目驗影本，故無 A 級。\n'
              % (len(quotes), stat,
                 sum(1 for q in quotes.values() if q.get('verify'))))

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
