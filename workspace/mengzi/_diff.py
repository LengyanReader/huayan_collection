# -*- coding: utf-8 -*-
import sys
import unicodedata
import yaml

sys.stdout.reconfigure(encoding='utf-8')


def key(text):
    return ''.join(ch for ch in text
                   if not ch.isspace() and not unicodedata.category(ch).startswith(('P', 'Z', 'S')))


art = key(open('docs/宗派研究/孟子：性善、仁政與士的尊嚴.md', encoding='utf-8').read())
qs = yaml.safe_load(open('workspace/mengzi/quotes.yaml', encoding='utf-8'))
for q in qs:
    kq = key(q['quote'])
    if kq in art:
        continue
    # longest common prefix against any window start
    best = (0, -1)
    for i in range(len(art)):
        n = 0
        while n < len(kq) and i + n < len(art) and art[i + n] == kq[n]:
            n += 1
        if n > best[0]:
            best = (n, i)
    n, i = best
    print('%s MISS at %d/%d  article[...]=%s | quote[...]=%s' %
          (q['id'], n, len(kq), art[max(0, i - 10):i + 30], kq[max(0, n - 10):n + 30]))
