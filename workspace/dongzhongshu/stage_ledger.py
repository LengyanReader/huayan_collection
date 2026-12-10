# -*- coding: utf-8 -*-
"""Append the L.564 ledger entry and stage it on top of HEAD content."""
import subprocess
import sys
import tempfile
import os

sys.stdout.reconfigure(encoding='utf-8')

PATH = '.harness/ledger.md'
BLOCK = (
    '\n- **獨立文章·L.564《董仲舒》成篇入站**（2026-12-10）：`workspace/dongzhongshu/` 157 條引文全由切片生成並逐字回源'
    '（verify_quotes 五段 PASS，B=128／C=29；本系列無 A 級）；來源 77 條快照（manifest B=58／C=19），'
    '四庫本《春秋繁露》十七卷 62,286 字為定本、四部叢刊景武英殿聚珍本 60,928 字對校、維基文庫點校本 59,409 字作句讀，'
    '三本各十七卷、二本各八十二篇；正文 24 節、7 圖、20 表、25 段 EN、正文 34,947 CJK（全篇 51,191 CJK）；'
    '`standalone_articles.yaml` 增 `dongzhongshu`（ruxue／6）、`navigation.yaml`、重建文章頁／目錄頁（143 篇）／gap 頁；'
    '390px 0 溢出、console 無 error。待核：生卒（前 179–前 104 為後人推定）、三策年份（建元元年 vs 元光元年）、'
    '「罷黜百家」語出〈武帝紀〉贊而非董奏、「獨尊儒術」語源、八十二篇與百二十三篇之關係、《春秋決獄》輯佚、'
    '膠西相年代、高廟火災年份、四庫與點校篇目互異。push 未授權。\n'
)

data = open(PATH, 'rb').read().decode('utf-8')
i = data.find('\n- **獨立文章·L.564')
assert i > 0, 'L.564 block not found'
data = data[:i] + BLOCK
open(PATH, 'wb').write(data.encode('utf-8'))

head = subprocess.run(['git', 'show', 'HEAD:' + PATH], capture_output=True)
assert head.returncode == 0
staged = head.stdout.decode('utf-8') + BLOCK
tmp = os.path.join(tempfile.gettempdir(), 'stg_ledger.md')
open(tmp, 'wb').write(staged.encode('utf-8'))
sha = subprocess.run(['git', 'hash-object', '-w', tmp], capture_output=True, text=True).stdout.strip()
subprocess.run(['git', 'update-index', '--cacheinfo', '100644,%s,%s' % (sha, PATH)], check=True)
print('staged', PATH, sha[:10])
print(open(PATH, encoding='utf-8').read()[-600:])
