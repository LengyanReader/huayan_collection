# -*- coding: utf-8 -*-
"""自動提案：以正文按語中的「」短句定位快照，產生候選引文。"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
keys = [k for k, v in manifest.items() if v.get('usable_for_quotes') and
        os.path.isfile(os.path.join(SRC, k + '.txt'))]
raw = {k: open(os.path.join(SRC, k + '.txt'), encoding='utf-8').read() for k in keys}

def flat(s):
    return re.sub(r'[\s\u200b]+', '', s)

flatd = {k: flat(v) for k, v in raw.items()}

def sentence_end(t, i):
    for j in range(i, min(len(t), i + 400)):
        if t[j] in '。！？':
            return j + 1
    return min(len(t), i + 200)

def sentence_start(t, i):
    for j in range(i, max(-1, i - 300), -1):
        if t[j] in '。！？；':
            return j + 1
    return 0

parts = []
for f in sorted(os.listdir(os.path.join(HERE, 'parts'))):
    if f.endswith('.md'):
        parts.append((f, open(os.path.join(HERE, 'parts', f), encoding='utf-8').read()))

rows = []
for fname, body in parts:
    for m in re.finditer(r'@@(q\d{3})@@', body):
        rows.append((m.group(1), fname, m.end(), body))

out = []
for qid, fname, pos, body in rows:
    tail = body[pos:pos + 420]
    phrases = [p for p in re.findall(r'「([^」]{3,40})」', tail)]
    # 候選：找同一 key 內、所有命中彼此相距 < 900 字
    best = None
    for k, ft in flatd.items():
        hits = []
        for p in phrases:
            fp = flat(p)
            idx = ft.find(fp)
            if idx >= 0:
                hits.append((idx, idx + len(fp), p))
        if len(hits) < 2:
            continue
        hits.sort()
        span = hits[-1][1] - hits[0][0]
        if span > 900:
            continue
        score = (len(hits), -span)
        if best is None or score > best[0]:
            best = (score, k, hits)
    out.append((qid, fname, tail, best))

with open(os.path.join(HERE, 'proposal.txt'), 'w', encoding='utf-8', newline='\n') as fh:
    for qid, fname, tail, best in out:
        fh.write('=' * 24 + ' %s %s\n' % (qid, fname))
        fh.write('CTX: %s\n' % tail.replace('\n', ' ')[:200])
        if not best:
            fh.write('  ?? 無雙命中\n\n')
            continue
        score, k, hits = best
        ft = flatd[k]
        s = sentence_start(ft, hits[0][0])
        e = sentence_end(ft, hits[-1][1])
        quote = ft[s:e]
        fh.write('  KEY %s 命中%d\n' % (k, score[0]))
        fh.write('  Q[%d]: %s\n\n' % (len(quote), quote[:400]))
print('done', len(out))
