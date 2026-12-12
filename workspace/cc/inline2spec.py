# -*- coding: utf-8 -*-
"""Convert inline blockquotes in parts/*.md into qNNN placeholders + quotes.yaml."""
import glob
import json
import os
import re
import shutil
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))

KEYMAP = [
    (r'宋史.*四百五十七', 'songshi_457'),
    (r'宋史.*四百三十五', 'songshi_435'),
    (r'宋史.*四百三十一', 'songshi_431'),
    (r'宋史.*二百六', 'songshi_206'),
    (r'宋史.*二百二', 'songshi_202'),
    (r'宋史.*四百二十七', 'songshi_427'),
    (r'東都事略', 'dongdu_118'),
    (r'續資治通鑑長編', 'xuzizhi_9'),
    (r'太華希夷志', 'taihua'),
    (r'邵氏聞見錄', 'shaoshi_7'),
    (r'湘山野錄.*卷上', 'xiangshan_s'),
    (r'湘山野錄.*卷下', 'xiangshan_x'),
    (r'貴耳集', 'guier'),
    (r'澠水燕談錄', 'mianshui_4'),
    (r'玉壺清話', 'yuhu'),
    (r'陰真君還丹歌註', 'yinzhenjun'),
    (r'正易心法', 'zhengyi'),
    (r'宋元學案', 'songyuan_009'),
    (r'太極圖說', 'taijitushuo'),
    (r'通書', 'tongshu'),
    (r'郡齋讀書志', 'junzhai'),
    (r'直齋書錄解題', 'zhizhai'),
]

SIMPLIFY = str.maketrans('傳復無會萬黃須處實', '传复无会万黄须处实')


def key_of(cite):
    for pat, key in KEYMAP:
        if re.search(pat, cite):
            return key
    raise SystemExit('cannot map cite: ' + cite)


def main():
    if not os.path.isdir(os.path.join(HERE, 'parts_inline')):
        shutil.copytree(os.path.join(HERE, 'parts'), os.path.join(HERE, 'parts_inline'))
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    quotes = []
    n = 0
    for path in sorted(glob.glob(os.path.join(HERE, 'parts', 'p*.md'))):
        lines = open(path, encoding='utf-8').read().split('\n')
        out = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith('> 「'):
                body = []
                j = i
                cite_line = None
                while j < len(lines) and lines[j].startswith('>'):
                    if lines[j].startswith('> ——'):
                        cite_line = lines[j][2:].strip()
                        break
                    body.append(lines[j][2:].strip())
                    j += 1
                if cite_line is None:
                    out.append(line)
                    i += 1
                    continue
                raw = '\n'.join(body)
                m = re.match(r'^「(.*)」$', raw, re.S)
                if not m:
                    raise SystemExit('quote not wrapped: %r in %s' % (raw[:40], path))
                quote = m.group(1)
                m2 = re.match(r'^——(.*)，([ABCD])(〔[^〕]*〕)?$', cite_line)
                if not m2:
                    raise SystemExit('bad cite line: %r' % cite_line)
                cite, grade, note = m2.group(1), m2.group(2), m2.group(3) or ''
                key = key_of(cite)
                n += 1
                qid = 'q%03d' % n
                verify = quote.translate(SIMPLIFY) if key == 'zhengyi' else ''
                quotes.append({
                    'id': qid,
                    'key': key,
                    'quote': quote,
                    'cite': cite,
                    'note': note,
                    'grade': grade,
                    'verify': verify,
                    'snapshot_revid': manifest[key]['revid'],
                })
                out.append('@@%s@@' % qid)
                i = j + 1
                continue
            out.append(line)
            i += 1
        open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))

    with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8', newline='\n') as f:
        yaml.safe_dump(quotes, f, allow_unicode=True, sort_keys=False,
                       default_flow_style=False, width=1000)
    print('converted', n, 'quotes')


if __name__ == '__main__':
    main()
