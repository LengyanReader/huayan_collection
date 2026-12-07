# -*- coding: utf-8 -*-
"""Stage only this batch's hunks for shared append-only docs.

PLAN.md / PROGRESS.md / ledger.md / standalone_articles.yaml carry other
batches' uncommitted edits.  We build the staged blob from HEAD plus our
own appended section, then point the index at it via update-index, leaving
the working copies untouched.
"""
import hashlib
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def head_bytes(rel):
    return subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + rel],
                          check=True, capture_output=True).stdout


def work_text(rel):
    with open(os.path.join(ROOT, rel), 'rb') as f:
        return f.read().replace(b'\r\n', b'\n').decode('utf-8')


def write_blob(data):
    sha = hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest()
    subprocess.run(['git', '-C', ROOT, 'hash-object', '-w', '--stdin'],
                   input=data, check=True, capture_output=True)
    return sha


def stage(rel, data):
    sha = write_blob(data)
    subprocess.run(['git', '-C', ROOT, 'update-index', '--add', '--cacheinfo',
                    '100644,%s,%s' % (sha, rel)], check=True)
    print('staged', rel, len(data), 'bytes', sha[:10])


# 1. registry: HEAD + xunzi entry
rel = 'data/translation/standalone_articles.yaml'
text = head_bytes(rel).decode('utf-8').replace('\r\n', '\n')
ANCHOR = "  updated_at: '2026-12-04'\n- id: daojia-origins"
ENTRY = """  updated_at: '2026-12-04'
- id: xunzi
  group: 儒学与经学
  family: ruxue
  order_in_group: 5
  title: 荀子：性惡、禮義與一個被重估兩千年的人
  title_en: 'Xunzi: Bad Nature, Ritual Rightness, and a Man Revalued for Two Thousand Years'
  title_sub: 四層史料 · 其人其書 · 性偽禮義 · 天論解蔽 · 正名性惡 · 王制議兵 · 荀學升降
  doc: docs/宗派研究/荀子：性惡、禮義與一個被重估兩千年的人.md
  back:
    tab: gap
    label: 文献页 · 儒学与经学
  updated_at: '2026-12-07'
- id: daojia-origins"""
assert text.count(ANCHOR) == 1, text.count(ANCHOR)
stage(rel, text.replace(ANCHOR, ENTRY, 1).encode('utf-8'))

# 2. append-only docs: HEAD + our tail
TAILS = {
    'tasks/PLAN.md': '\n\n### L.562（獨立文章）· 2026-12-07',
    'tasks/PROGRESS.md': '\n\n---\n\n2026-12-07 · 《荀子》篇交付記錄',
    '.harness/ledger.md': '\n\n- **獨立文章·L.562《荀子》成篇入站**',
}
for rel, marker in TAILS.items():
    work = work_text(rel)
    i = work.find(marker)
    assert i > 0, (rel, marker)
    tail = work[i:]
    assert work.count(marker) == 1, (rel, work.count(marker))
    stage(rel, head_bytes(rel) + tail.encode('utf-8'))
