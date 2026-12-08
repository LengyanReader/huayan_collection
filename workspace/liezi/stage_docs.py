# -*- coding: utf-8 -*-
"""只暫存本批（列子）在共用 append-only 文件中的尾段。

PLAN.md / PROGRESS.md / ledger.md 仍帶三語線 L.519 的未提交改動；
以 HEAD + 本批尾段造 blob，經 update-index 暫存，工作區不動。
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


TAILS = {
    'tasks/PLAN.md': '### L.563（獨立文章）· 2026-12-08 · 《列子》篇完成',
    'tasks/PROGRESS.md': '## 獨立文章·L.563《列子》交付（2026-12-08）',
    '.harness/ledger.md': '- **獨立文章·L.563《列子》成篇入站**（2026-12-08）',
}

for rel, marker in TAILS.items():
    work = work_text(rel)
    assert work.count(marker) == 1, (rel, work.count(marker))
    i = work.find(marker)
    tail = work[i:]
    stage(rel, head_bytes(rel) + tail.encode('utf-8'))
