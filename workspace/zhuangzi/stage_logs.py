# -*- coding: utf-8 -*-
"""Append the L.561 (Zhuangzi) log block to four logs, stage HEAD+block blobs,
then mirror the same block into the worktree files."""
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\DA_Practice\huayan_collection'
os.chdir(ROOT)

PROGRESS = """
---

2026-12-06 · 《莊子》篇交付記錄

- **成篇**：`docs/宗派研究/莊子：逍遙、齊物與一個被註疏了兩千年的人.md`，凡例＋閱讀路徑＋導論＋十七節＋結論＋附錄 A–D 與參考來源；正文 34,999 CJK（全文 42,063）、7 幅自繪 SVG、23 表、逐節 EN 20 段。
- **引文**：132 條（q001–q132），由 `workspace/zhuangzi/mkquotes.py` 自 98 個快照切片；`verify_quotes.py` 五段 ALL CHECKS PASSED（manifest 完整性／校驗器自測／三十三篇篇題與首句／逐字回源／正文使用 132 條）。信度 A 2／B 108／C 22／D 0。
- **來源升級**：新建 `witness.py`／`witness.yaml`，逐來源記版本、藏地／影本（IA identifier）、信度級與核對方式；`locate_vol.py` 以「篇→卷」硬映射加六字窗、分段兩法，把 132 條引文定位到道藏本《南華真經註疏》三十五卷（卷↔篇對照與段校見附錄 B、D）。
- **影本親核**：IA `02092062.cn` 頁3（疏序首）、頁5–6（三釋・支遁義）、頁12（卷一卷首）；冊十頁1＝卷十四〈天地〉、末冊頁1＝卷三十四〈列禦寇〉。影本裁去版心，無函號葉次，葉碼一律〔待核〕。
- **代本隔離**：八種莊子書的 IA OCR 全廢（繁體木刻被誤識為簡體），故只作影本親核與分段比對，不作引文來源；《莊子集釋》僅得殘頁 211 字、《莊子集解》未得正文，均 `usable_for_quotes=false` 並記 `edition_note`。
- **入站**：`standalone_articles.yaml` 增 `zhuangzi`（道家與道教、`daojia`、`order_in_group: 3`）；`navigation.yaml` 增子目；重建 `articles/zhuangzi.html`（276 KB）／`articles/index.html`／`tabs/gap.html`；建站以 HEAD 登記表暫換，避開他批工作區修訂。
- **門禁**：`python .harness/check.py .` → OK；`verify_quotes.py` → ALL CHECKS PASSED；390px 量測 `docSW=390 / innerWidth=390`、0 溢出、console 無 error；`verify_demo.py` 對 `articles/zhuangzi.html` 報 all checks。
- **待核**：莊周生卒與國別、蒙之宋梁、郭象刪篇動機、篇卷分合、道藏原刻葉次、影本冊次（卷一、十、二十二以外）、王闓運與章炳麟底本（詳正文與附錄 A、C）。
- **授權邊界**：本地 commit；push 未授權。
"""

LEDGER = """
- **獨立文章·L.561《莊子》成篇入站**（2026-12-06）：`workspace/zhuangzi/` 98 快照；132 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS）；正文 18 節＋7 圖＋23 表＋20 段 EN、34,999 CJK（全文 42,063）。來源升級：`witness.yaml` 逐條記版本・影本・信度，道藏本《南華真經註疏》以 IA 二十二冊影本親核卷首與卷一（A 2 條）、其餘以分段回檢三十五卷（B 108／C 22）。影本裁版心，葉碼〔待核〕。`standalone_articles.yaml` 增 `zhuangzi`（daojia／3）、`navigation.yaml` 增子目；390px 0 溢出、console 無 error。待核：生卒國別、蒙之宋梁、刪篇動機、篇卷分合、道藏葉次、影本冊次。push 未授權。
"""

NEXT = """
 L.561（獨立文章）· 2026-12-06 · 《莊子》篇成篇、來源升級與入站

- **成篇**：`docs/宗派研究/莊子：逍遙、齊物與一個被註疏了兩千年的人.md`，凡例＋閱讀路徑＋導論＋十七節＋結論＋附錄 A（年表）／B（引文索引 132 列，增「卷・段校」欄）／C（未竟書目）／D（卷篇對照・影本清單・注家名錄）＋參考來源表；正文 34,999 CJK、7 幅自繪 SVG、23 表、逐節 EN 20 段。
- **來源升級**：新增 `witness.py`／`witness.yaml`；四級信度 A 影本親核／B 定本錄文／C 通行錄文／D 轉引，逐條標注。道藏本《南華真經註疏》用 IA `02092062.cn`–`02092083.cn` 二十二冊影本（2,499 頁）比對：卷首題簽、郭象序、成玄英疏序（頁3、5–6）、卷一卷首（頁12）、冊十頁1（卷十四）、末冊頁1（卷三十四）已目驗；影本裁去版心，無函號葉次，引文止於「卷次＋影本頁序」，原刻葉碼〔待核〕。
- **引文**：132 條（q001–q132）全由快照切片；`verify_quotes.py` 五段 ALL CHECKS PASSED；附錄 B 由 `assemble.py` 自動生成，含版本・篇、卷・段校、所在節、字數、信度五欄。
- **代本隔離**：八種莊子書 IA OCR 全廢，只作影本親核與分段比對；《莊子集釋》殘頁 211 字、《莊子集解》未得正文，均隔離。
- **入站**：`standalone_articles.yaml` 增 `zhuangzi`（道家與道教、`daojia`、`order_in_group: 3`）；`navigation.yaml` 增子目；重建 `articles/zhuangzi.html`（276 KB）／`articles/index.html`／`tabs/gap.html`；建站以 `git show HEAD:` 暫換登記表。
- **門禁**：`.harness/check.py` OK；`verify_quotes.py` ALL CHECKS PASSED；390px 0 溢出、console 無 error；`verify_demo` 對文章頁 all checks。
- **待核**：莊周生卒國別、蒙之宋梁、郭象刪篇動機、篇卷分合、道藏原刻葉次、影本冊次（卷一、十、二十二以外）、王闓運與章炳麟底本。
- **授權邊界**：本地 commit；push 未授權。
"""

PLAN_TAIL = """
- **交付（2026-12-06）**：正文十七節＋結論＋附錄 A–D 已成篇，正文 34,999 CJK、7 圖、23 表、20 段 EN；132 條引文裝配完成，`verify_quotes.py` 五段 PASS。來源升級：`witness.yaml` 逐來源記版本・影本・信度（A 2／B 108／C 22／D 0），道藏本《南華真經註疏》以 IA 二十二冊影本親核卷首與卷一，並以「篇→卷」映射把 132 條引文定位到三十五卷；影本裁版心，葉碼〔待核〕。已登記入站並重建文章頁、目錄頁、gap 頁；390px 0 溢出；本地 commit，push 未授權。
"""


def stage_block(rel, block):
    head = subprocess.run(['git', 'show', 'HEAD:' + rel], capture_output=True, check=True,
                          cwd=ROOT).stdout.decode('utf-8')
    if not head.endswith('\n'):
        head += '\n'
    blob = subprocess.run(['git', 'hash-object', '-w', '--stdin'],
                          input=(head + block).encode('utf-8'),
                          capture_output=True, check=True, cwd=ROOT).stdout.decode().strip()
    subprocess.run(['git', 'update-index', '--add', '--cacheinfo',
                    '100644,%s,%s' % (blob, rel)], check=True, cwd=ROOT)
    # mirror into worktree without touching other batches' lines
    cur = io.open(os.path.join(ROOT, rel), encoding='utf-8').read()
    if block not in cur:
        if not cur.endswith('\n'):
            cur += '\n'
        io.open(os.path.join(ROOT, rel), 'w', encoding='utf-8', newline='\n').write(cur + block)
    print('staged + mirrored', rel, len(head + block))


for rel, block in [('tasks/PROGRESS.md', PROGRESS), ('.harness/ledger.md', LEDGER),
                   ('docs/工程治理/next-phase-plan.md', NEXT), ('tasks/PLAN.md', PLAN_TAIL)]:
    stage_block(rel, block)
