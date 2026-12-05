# -*- coding: utf-8 -*-
"""Append the L.560 log block to three logs and stage HEAD+block blobs,
so other batches' uncommitted lines stay out of this commit."""
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
os.chdir(ROOT)

PROGRESS = """
---

2026-12-05 · 《老子》篇交付記錄

- **成篇**：`docs/宗派研究/老子：道、無為與一個被神化的作者.md`，凡例＋閱讀路徑＋導論＋十四節＋結論，附錄 A–D 與參考來源；34,996 CJK、7 圖、11 表、16 段 EN。
- **引文**：122 條（q001–q122），全由 `workspace/laozi/mkquotes.py` 自 50 個代本快照切片，未手打；`verify_quotes.py` 五段 ALL CHECKS PASSED（manifest 完整性／校驗器自測／王弼 81 章與河上公 37+44 章題／逐字回源／正文使用 122 條）；分級 A=107／B=15。
- **版本**：郭店簡、帛書、王弼本、河上公章句、想爾注、傅奕本並列；避諱改字（邦→國、恆→常、玄→元）與簡本整理符號均照錄並說明，不歸一。
- **代本隔離**：帛書甲／乙正文被 sectionlabel 吞沒、憨山注 stub、《後漢書·襄楷傳》奏疏正文空、《宋史·禮志八》實為文宣王廟，均設 `usable_for_quotes=false` 並記 `edition_note`。
- **入站**：`standalone_articles.yaml` 增 `laozi`（道家與道教、`daojia`、`order_in_group: 2`）；`navigation.yaml` 增子目；重建 `articles/laozi.html`（236 KB）／`articles/index.html`／`tabs/gap.html`。建站以 HEAD 登記表暫換，避開他人工作區修訂。
- **門禁**：`python .harness/check.py .` → OK；文章頁、目錄頁、gap 頁 console 無 error；390px 量測文章頁與目錄頁 0 溢出。
- **待核**：老子生卒籍貫、孔子問禮之年、關為何關、太史儋與「百二十九年」、世系八代、北大漢簡分章字數、傅奕本淵源、避諱改字推論、想爾注與《清靜經》《感應篇》成書年代（詳正文與附錄 A）。
- **授權邊界**：本地 commit；push 未授權。
"""

LEDGER = """
- **獨立文章·L.560《老子》成篇入站**（2026-12-05）：`workspace/laozi/` 50 代本快照；122 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，A=107／B=15）；正文 16 節＋7 圖＋16 段 EN、34,996 CJK；附錄 A 年表／B 引文索引 122 列／C 未竟書目／D 版本與注家名錄。帛書甲乙正文缺失、憨山 stub、襄楷奏疏空、宋史禮志八誤配，均隔離並記 edition_note。`standalone_articles.yaml` 增 `laozi`（daojia／2）、`navigation.yaml` 增子目；390px 0 溢出、console 無 error。待核：生卒籍貫、問禮之年、關名、太史儋年代、世系、北大簡分章、傅奕本源、避諱推論、道教經典年代。push 未授權。
"""

NEXT = """
 L.560（獨立文章）· 2026-12-05 · 《老子》篇成篇與入站

- **成篇**：`docs/宗派研究/老子：道、無為與一個被神化的作者.md`，導論＋十四節＋結論＋附錄 A（年表）／B（引文索引 122 列）／C（未竟書目）／D（版本與注家名錄）＋參考來源表；34,996 CJK、7 幅自繪 SVG、11 表、逐節 EN 16 段。
- **來源**：`workspace/laozi/` 50 快照，含王弼本經注、河上公道／德經經注、郭店簡、帛書校勘版、想爾注、傅奕本、史漢隋唐至元明諸史、御註四種、朱熹韓愈王夫之；`manifest.json` 記 `revid`、`fetched_at` 2026-12-04、SHA-256、`evidence_tier`、`usable_for_quotes`。
- **引文**：122 條（q001–q122）全由快照切片生成；`verify_quotes.py` 五段 ALL CHECKS PASSED；`assemble.py` 以 `@@qNNN@@` 裝配並自動生成附錄 B。
- **入站**：`standalone_articles.yaml` 增 `laozi`（道家與道教、`daojia`、`order_in_group: 2`）；`navigation.yaml` 增子目；重建 `articles/laozi.html`／`articles/index.html`／`tabs/gap.html`；建站以 `git show HEAD:` 暫換登記表。
- **門禁**：`.harness/check.py` OK；三頁 console 無 error；390px 文章頁與目錄頁 0 溢出（gap 頁側欄為既有離屏結構，文檔 scrollWidth 371）。
- **待核**：生卒籍貫、問禮之年、關名、太史儋與百二十九年、世系八代、北大漢簡分章字數、傅奕本淵源、避諱改字、想爾注與《清靜經》《感應篇》年代。
- **授權邊界**：本地 commit；push 未授權。
"""

PLAN_TAIL = """
- **交付（2026-12-05）**：正文 16 節＋附錄 A–D 已成篇，34,996 CJK、7 圖、11 表、16 段 EN；122 條引文裝配完成，`verify_quotes.py` 五段 PASS；已登記入站並重建文章頁、目錄頁、gap 頁；本地 commit，push 未授權。
"""


def stage_block(rel, block, mode='append'):
    head = subprocess.run(['git', 'show', 'HEAD:' + rel], capture_output=True, check=True,
                          cwd=ROOT).stdout.decode('utf-8')
    if not head.endswith('\n'):
        head += '\n'
    new = head + block
    blob = subprocess.run(['git', 'hash-object', '-w', '--stdin'], input=new.encode('utf-8'),
                          capture_output=True, check=True, cwd=ROOT).stdout.decode().strip()
    subprocess.run(['git', 'update-index', '--add', '--cacheinfo', '100644,%s,%s' % (blob, rel)],
                   check=True, cwd=ROOT)
    print('staged', rel, len(new))


stage_block('tasks/PROGRESS.md', PROGRESS)
stage_block('.harness/ledger.md', LEDGER)
stage_block('docs/工程治理/next-phase-plan.md', NEXT)
stage_block('tasks/PLAN.md', PLAN_TAIL)
