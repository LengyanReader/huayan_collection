# -*- coding: utf-8 -*-
"""Append L.559 log blocks to PLAN/PROGRESS/ledger/next-phase-plan; save blocks for staged commit."""
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

PLAN = """### L.559（獨立文章）· 2026-12-04 · 《孟子》篇成篇與入站

- **檔位**（沿用《孔子》篇）：內容取 Exploratory（性善為潛能論、仁政為藍圖與倫理、民貴非民主、亞聖為層累稱號），篇幅守 Elevated（實測 29,198 CJK、8 幅自繪資訊圖、23 張表）；正文繁體（決策 #23），行文從「簡明、高效、準確、古雅」。
- **來源庫**：`workspace/mengzi/` 32 個快照；《孟子》十四篇白文（維基文庫分章本）、趙岐《孟子題辭解》與《孟子註疏》卷01 抽樣、《史記》卷七十四、《漢書》卷三十、《隋書（四庫）》卷三十四、《舊唐書》卷二十四、《宋史》卷一百五、《明史》卷五十與卷一百三十九、朱熹《孟子序說》《讀論語孟子法》、《論衡（四庫）》卷十、《原道》、《孟子字義疏證》、《列女傳》卷一、《鄒縣重修亞聖孟子廟碑》、《荀子·非十二子》、《韓非子·顯學》。`manifest.json` 逐條記代本 URL、`revid`、`fetched_at` 2026-12-03、清洗後 SHA-256 與 `evidence_tier`。
- **引文**：116 條（q001–q116），全部由快照切片生成，未手打；`verify_quotes.py` 五段（manifest／自測／分章／回源／正文使用）ALL CHECKS PASSED。分章核對後修正 5 條 note（q030、q037、q060、q061、q107），重跑切片並複驗。
- **分章實測**：十四篇 7／16／9／14／5／10／28／33／9／9／20／16／46／38，合 260 章；《滕文公上》第三章「滕文公問為國」標目脫漏，代本標目作 1、2、4、5，已於凡例與附錄 B 說明，並列趙岐 261 章與代本 260 章之差。
- **正文**：凡例、閱讀路徑、導論、十五節、結論，共 16 節；圖一至圖八；逐節 EN corresponding 18 段；附錄 A 年表／B 引文篇章索引（116 列）／C 未竟書目／D 弟子從祀名單；參考來源表列 19 項代本與訪問日期。
- **站點**：`data/translation/standalone_articles.yaml` 新增 `mengzi`（儒學與經學、`ruxue`、`order_in_group: 4`、`back: gap`）；`data/navigation.yaml` 儒學與經學子目增《孟子》連結；重建 `articles/mengzi.html`、`articles/index.html`、`tabs/gap.html`。
- **主頁入口**：`web/demo/index.html` 新增 `a.entry-bar`「独立文章 · 全文总目录」，直達 `articles/index.html`；390px iframe 量測 0 溢出（首頁、目錄、孟子頁三處），瀏覽器 console 無 error。
- **待核**：字子車／子輿、受業子思之門人 vs 親受業於子思、生卒年、伐燕年代、宋封鄒國公確年（碑作元豐六年，與《宋史》繫年不合）、洪武罷配享年數、《孟子節文》刪削八十五條之數。
- **授權邊界**：本地 commit；push 與發布未授權。
"""

PROGRESS = """## L.559（獨立文章）· 2026-12-04 · 《孟子》篇交付記錄

- **成篇**：`docs/宗派研究/孟子：性善、仁政與士的尊嚴.md`，凡例＋閱讀路徑＋導論＋十五節＋結論，附錄 A–D 與參考來源；29,198 CJK、8 圖、23 表、18 段 EN。
- **引文**：116 條（q001–q116），`workspace/mengzi/mkquotes.py` 由快照切片生成；`verify_quotes.py` 五段 ALL CHECKS PASSED（manifest 雜湊／切片自測／分章計數／逐條回源／正文使用）。
- **分章**：實測 260 章；《滕文公上》第三章標目脫漏，標目作 1、2、4、5；趙岐稱 261 章，差在《梁惠王》篇，兩存並說明。
- **代本缺陷處理**：《梁惠王上》6 引號錯亂（q003 改取末段）、《公孫丑上》q012／q013 起句殘缺引號（改從句中起切）、《告子上》「萬zh:鍾」模板殘留（q050 避開）；《隋書（四庫）》諱字與 OCR 殘損處只引可判讀片段。
- **入站**：`standalone_articles.yaml` 增 `mengzi`（`ruxue`、`order_in_group: 4`）；`navigation.yaml` 增子目；重建 `articles/mengzi.html`（219 KB）、`articles/index.html`、`tabs/gap.html`。
- **主頁入口**：`web/demo/index.html` 加 `entry-bar` 直達 `articles/index.html`；390px 量測首頁、目錄、文章頁皆 0 溢出，console 無 error。
- **門禁**：`python .harness/check.py .` → OK；`verify_quotes.py` → ALL CHECKS PASSED。
- **待核**：字號、師承、生卒、伐燕、元豐封爵年、洪武罷配享、節文條數（詳正文與附錄 A）。
- **授權邊界**：本地 commit；push 未授權。
"""

LEDGER = """- **獨立文章·L.559《孟子》成篇入站**（2026-12-04）：`workspace/mengzi/` 32 快照；116 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS）；正文 16 節＋8 圖＋18 段 EN、29,198 CJK；附錄 A 年表／B 引文索引 116 列／C 未竟書目／D 從祀名單；分章實測 260 章（滕文公上第三章標目脫漏，已說明）。`standalone_articles.yaml` 增 `mengzi`（ruxue／4）、`navigation.yaml` 增子目；主頁 `index.html` 新增 `entry-bar` 直達 `articles/index.html`，390px 0 溢出、console 無 error。待核：字號、師承、生卒、伐燕、元豐封爵年、洪武罷配享、節文條數。push 未授權。
"""

NEXT = """### L.559（獨立文章）· 2026-12-04 · 《孟子》篇成篇與入站

- **成篇**：`docs/宗派研究/孟子：性善、仁政與士的尊嚴.md`，16 節＋附錄 A（年表）／B（引文篇章索引 116 列）／C（未竟書目）／D（弟子從祀名單）＋參考來源表；29,198 CJK、8 幅自繪 SVG、23 表、逐節 EN 18 段。
- **來源**：`workspace/mengzi/` 32 快照，《孟子》十四篇白文＋趙岐題辭與注疏抽樣＋史漢隋唐至明清禮志＋朱熹序說＋論衡／原道／戴震＋列女傳＋鄒縣廟碑＋荀韓；`manifest.json` 記 `revid`、`fetched_at` 2026-12-03、SHA-256、`evidence_tier`。
- **引文**：116 條（q001–q116）全由快照切片生成；`verify_quotes.py` 五段 ALL CHECKS PASSED；分章核對修正 5 條 note 後重跑。
- **分章**：實測 260 章；《滕文公上》第三章標目脫漏（標目 1、2、4、5）；趙岐 261 章與代本 260 章之差列附錄 B，不作「誰錯」之斷。
- **入站**：`standalone_articles.yaml` 增 `mengzi`（儒學與經學、`ruxue`、`order_in_group: 4`）；`navigation.yaml` 增子目；重建 `articles/mengzi.html`／`articles/index.html`／`tabs/gap.html`。建站以 `git show HEAD:` 暫換登記表，避開 L.539 工作區修訂。
- **主頁入口**：`web/demo/index.html` 新增 `.entry-bar` 獨立文章總目入口；390px 量測 0 溢出、console 無 error。
- **待核**：字子車／子輿、受業子思兩說、生卒年、伐燕年代、宋封鄒國公確年、洪武罷配享年數、《孟子節文》刪除條數。
- **授權邊界**：本地 commit；push 未授權。
"""

targets = [
    ('tasks/PLAN.md', PLAN),
    ('tasks/PROGRESS.md', PROGRESS),
    ('.harness/ledger.md', LEDGER),
    ('docs/工程治理/next-phase-plan.md', NEXT),
]

blocks = {}
for path, block in targets:
    s = open(path, encoding='utf-8').read()
    assert 'L.559' not in s, path
    s = s.rstrip('\n') + '\n\n' + block
    open(path, 'w', encoding='utf-8').write(s)
    blocks[path] = block
    print('appended', path, len(s))

json.dump(blocks, open('workspace/mengzi/_log_blocks.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
