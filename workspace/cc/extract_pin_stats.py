# -*- coding: utf-8 -*-
"""Per-pin measured statistics for 八十華嚴 (CBETA T10n0279).

Output: workspace/cc/pin_stats.json
Method: split XML at <cb:div type="pin"> boundaries; strip markup;
count CJK chars, paragraph elements (<p>), verse blocks (<lg>), verse lines (<l>),
and the juan (fascicle) span recorded in <milestone unit="juan"/>.
"""
import html
import io
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

XML = 'data/references/cbeta/T10n0279.xml'
OUT = 'workspace/cc/pin_stats.json'

t = io.open(XML, encoding='utf-8').read()
body = t[t.find('<text>'):]

pin_re = re.compile(
    r'<cb:div type="pin"><cb:mulu level="1" n="(\d+)" type="品">([^<]+)</cb:mulu>'
)
starts = list(pin_re.finditer(body))

juan_re = re.compile(r'<milestone n="(\d+)" unit="juan"/>')
juan_pos = [(m.start(), int(m.group(1))) for m in juan_re.finditer(body)]


def juan_at(pos):
    cur = None
    for p, n in juan_pos:
        if p <= pos:
            cur = n
        else:
            break
    return cur


CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')


def strip_tags(s):
    s = re.sub(r'<head>.*?</head>', '', s, flags=re.S)  # drop running head (title)
    s = re.sub(r'<note[^>]*>.*?</note>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s)


rows = []
for i, m in enumerate(starts):
    nxt = starts[i + 1].start() if i + 1 < len(starts) else body.find('</text>')
    close = body.rfind('</cb:div>', m.start(), nxt)
    end = close + len('</cb:div>') if close != -1 else nxt
    chunk = body[m.start():end]
    text = strip_tags(chunk)
    rows.append({
        'no': int(m.group(1)),
        'title': m.group(2),
        'juan_start': juan_at(m.start()),
        'juan_end': juan_at(max(m.start(), end - 1)),
        'cjk': len(CJK.findall(text)),
        'p': len(re.findall(r'<p[ >]', chunk)),
        'lg': len(re.findall(r'<lg[ >]', chunk)),
        'l': len(re.findall(r'<l[ >]', chunk)),
        'chars': len(text),
    })

with io.open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)

print('pin\tjuan\tCJK\tp\tlg\tl\ttitle')
for r in rows:
    print('%2d\t%d-%d\t%d\t%d\t%d\t%d\t%s' % (
        r['no'], r['juan_start'], r['juan_end'], r['cjk'], r['p'], r['lg'], r['l'], r['title']))
print('TOTAL CJK', sum(r['cjk'] for r in rows))
