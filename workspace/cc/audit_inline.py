# -*- coding: utf-8 -*-
"""Parse inline blockquotes in parts/*.md and verify against snapshots."""
import glob
import json
import os
import re
import sys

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


def chrs(text):
    return re.sub(r'[^\u3400-\u9fff\uf900-\ufaff0-9A-Za-z]', '', text)


def key_of(cite):
    for pat, key in KEYMAP:
        if re.search(pat, cite):
            return key
    return None


def parse_parts():
    entries = []
    for path in sorted(glob.glob(os.path.join(HERE, 'parts', 'p*.md'))):
        lines = open(path, encoding='utf-8').read().split('\n')
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith('> 「'):
                body = []
                j = i
                cite = None
                while j < len(lines) and lines[j].startswith('>'):
                    if lines[j].startswith('> ——'):
                        cite = lines[j][2:].strip()
                        break
                    body.append(lines[j][2:].strip())
                    j += 1
                if cite is None:
                    i += 1
                    continue
                raw = '\n'.join(body)
                m = re.match(r'^「(.*)」$', raw, re.S)
                quote = m.group(1) if m else raw
                g = re.search(r'，([ABCD])(〔|$)', cite)
                grade = g.group(1) if g else '?'
                entries.append(dict(file=os.path.basename(path),
                                    quote=quote, cite=cite, grade=grade,
                                    key=key_of(cite)))
                i = j + 1
                continue
            i += 1
    return entries


def main():
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    entries = parse_parts()
    print('total quotes:', len(entries))
    bad = 0
    for n, e in enumerate(entries, 1):
        key = e['key']
        if not key or key not in manifest:
            print('[%02d] %s NO KEY | %s' % (n, e['file'], e['cite']))
            bad += 1
            continue
        src = chrs(open(os.path.join(HERE, 'sources', key + '.txt'), encoding='utf-8').read())
        quote = e['quote']
        if key == 'zhengyi':
            quote = quote.translate(str.maketrans('傳復無會萬黃須處實', '传复无会万黄须处实'))
        segs = [chrs(s) for s in re.split(r'…+', quote) if chrs(s)]
        pos = 0
        ok = True
        for s in segs:
            p = src.find(s, pos)
            if p < 0:
                ok = False
                print('[%02d] %s %s MISS | %s' % (n, e['file'], key, s[:60]))
                break
            pos = p + len(s)
        if not ok:
            bad += 1
        if e['grade'] == '?':
            print('[%02d] %s BAD GRADE | %s' % (n, e['file'], e['cite']))
            bad += 1
    print('bad:', bad)


if __name__ == '__main__':
    main()
