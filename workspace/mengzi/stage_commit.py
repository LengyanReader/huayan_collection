# -*- coding: utf-8 -*-
"""Stage L.559 (孟子) files only.

- Registry (standalone_articles.yaml), PLAN/PROGRESS/ledger are staged as
  "HEAD content + my block" so that the L.519 worktree edits stay uncommitted.
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
os.chdir(ROOT)


def git(*args, input_bytes=None):
    return subprocess.run(['git'] + list(args), capture_output=True,
                          input=input_bytes, check=True).stdout


def head_text(path):
    return git('show', 'HEAD:' + path).decode('utf-8').replace('\r\n', '\n')


def stage_content(path, content):
    sha = git('hash-object', '-w', '--stdin',
              input_bytes=content.encode('utf-8')).decode().strip()
    git('update-index', '--add', '--cacheinfo', f'100644,{sha},{path}')
    print('staged(blob)', path, sha[:10], len(content))


# 1. registry: HEAD + mengzi block
rel = 'data/translation/standalone_articles.yaml'
work = open(rel, encoding='utf-8').read().replace('\r\n', '\n')
start = work.index('- id: mengzi\n')
end = work.index('- id: daojia-origins\n', start)
block = work[start:end]
head = head_text(rel)
assert 'id: mengzi' not in head
stage_content(rel, head.replace('- id: daojia-origins\n', block + '- id: daojia-origins\n', 1))

# 2. append-only logs: HEAD + my block
blocks = json.load(open('workspace/mengzi/_log_blocks.json', encoding='utf-8'))
for path, blk in blocks.items():
    stage_content(path, head_text(path).rstrip('\n') + '\n\n' + blk)

# 3. ordinary files
paths = [
    'docs/宗派研究/孟子：性善、仁政與士的尊嚴.md',
    'data/navigation.yaml',
    'web/demo/index.html',
    'web/demo/articles/mengzi.html',
    'web/demo/articles/index.html',
    'web/demo/tabs/gap.html',
    'docs/工程治理/next-phase-plan.md',
    'workspace/mengzi/fetch_sources.py',
    'workspace/mengzi/enrich_manifest.py',
    'workspace/mengzi/mkquotes.py',
    'workspace/mengzi/verify_quotes.py',
    'workspace/mengzi/check_chapters.py',
    'workspace/mengzi/gen_appendix.py',
    'workspace/mengzi/build_site.py',
    'workspace/mengzi/manifest.json',
    'workspace/mengzi/quotes.yaml',
    'workspace/mengzi/appendix_b.md',
    'workspace/mengzi/sources',
]
git('add', '--', *paths)
print('added', len(paths), 'paths')
