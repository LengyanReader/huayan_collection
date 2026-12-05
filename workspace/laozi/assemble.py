# -*- coding: utf-8 -*-
"""Assemble the Laozi article from section parts and the quote registry.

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
OUT = os.path.join(ROOT, 'docs', '宗派研究', '老子：道、無為與一個被神化的作者.md')

CITE = {
    'laozi_wangbi_jing': '《老子》',
    'laozi_boshu_jiaoben': '《老子》帛書本',
    'guodian_laozi': '郭店楚簡《老子》',
    'laozi_heshang_shang_zhu': '河上公章句',
    'laozi_heshang_de_zhu': '河上公章句',
    'laozi_heshang_de': '河上公章句',
    'laozi_xianger': '《老子想爾注》',
    'hanfei_jielao': '《韓非子·解老》',
    'hanfei_yulao': '《韓非子·喻老》',
    'huainanzi_daoying': '《淮南子·道應訓》',
    'shiji_laozi': '《史記》卷六十三',
    'shiji_taishigong': '《史記》卷一三〇',
    'hanshu_yiwenzhi': '《漢書》卷三十',
    'suishu_jingjizhi_3': '《隋書》卷三十四',
    'liji_zengziwen': '《禮記·曾子問》',
    'zhuangzi_tianxia': '《莊子·天下》',
    'xunzi_tianlun': '《荀子·天論》',
    'laoziming': '《老子銘》',
    'liexianzhuan_shang': '《列仙傳》卷上',
    'weishu_shilao': '《魏書·釋老志》',
    'youlongzhuan': '《猶龍傳》',
    'taishang_hunyuan': '《太上混元老子史略》',
    'qingjingjing': '《太上清靜經》',
    'ganyingpian': '《太上感應篇》',
    'tanghuiyao_50': '《唐會要》卷五十',
    'jiutangshu_liyi_4': '《舊唐書》卷二十四',
    'jiutangshu_xuanzong': '《舊唐書》卷九',
    'xintangshu_xuanju': '《新唐書》卷四十四',
    'songshi_zhenzong': '《宋史》卷八',
    'yuanshi_shilao': '《元史》卷二〇二',
    'mingshi_lizhi_4': '《明史》卷五十',
    'tang_xuanzong_zhu': '唐玄宗《道德真經註》',
    'ming_taizu_zhu': '明太祖《道德真經註》',
    'wangfuzhi_yan': '王夫之《老子衍》',
    'hanshan_shang': '憨山《道德經註》',
    'zhuzi_yulei_125': '《朱子語類》卷一二五',
    'hanyu_yuandao': '韓愈《原道》',
}

SPECIAL = {
    'q122': '晁說之《老子道德經跋》',
}


def cite_of(q):
    qid = q['id']
    if qid in SPECIAL:
        return SPECIAL[qid]
    key = q['key']
    prefix = CITE[key]
    if key == 'laozi_wangbi_jing':
        chapter = q['note'].split('；')[0]
        return prefix + chapter
    return prefix


def blockquote(quote, cite, tier):
    lines = quote.split('\n')
    body = []
    for line in lines:
        body.append('> ' + line if line.strip() else '>')
    body[-1] = body[-1] + '（%s，%s）' % (cite, tier)
    return '\n'.join(body)


def main():
    quotes = {q['id']: q for q in yaml.safe_load(open(os.path.join(HERE, 'quotes.yaml'), encoding='utf-8'))}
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
                out_lines.append(blockquote(q['quote'], cite_of(q), q['evidence_tier']))
        chunks.append('\n'.join(out_lines))

    missing = [qid for qid in quotes if qid not in used]
    if missing:
        raise SystemExit('unused quotes: ' + ', '.join(missing))

    rows = []
    for qid in sorted(quotes):
        q = quotes[qid]
        label = cite_of(q) + '・' + q['note'].split('；')[0]
        rows.append('| %s | %s | %d |' % (label, used[qid], len(q['quote'])))
    table = ('| 版本・章 | 所在節 | 字數 |\n'
             '|---|---|---:|\n' + '\n'.join(rows))
    doc = '\n'.join(chunks).replace('<!--APPB-->', table)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(doc)
    cjk = len(re.findall(r'[\u4e00-\u9fff]', doc))
    print('wrote', OUT)
    print('quotes used', len(used), 'CJK', cjk, 'chars', len(doc))


if __name__ == '__main__':
    main()
