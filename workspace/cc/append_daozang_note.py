# -*- coding: utf-8 -*-
import io

progress_add = '''

## 校勘補記·道藏萬曆年份兩存（2026-12-13）

- **問題**：本地維基百科快照作「万历十五年（1607年）」；萬曆十五年為 1587，1607 為萬曆三十五年，年號與公元必有一誤。原稿判為「換算失準」，只記 1587，處置未安。
- **修訂**：`docs/道教研究/道藏通考.md` 改為兩存「萬曆十五年（1587）／三十五年（1607）」並標〔待核〕；正文、第六節 EN、時間軸、版本譜系圖、年表、來源注六處同步。
- **驗證**：`workspace/daozang/verify_quotes.py` 26 條引文全綠；重建站點後僅保留 `articles/daozang-tongkao.html`（doc_md 與 md 逐字相等）與 `articles/index.html`（字數 186,476／162,687），其餘 205 檔版本串變動已還原。
- **待核**：仍宜查《明實錄》《道藏提要》定 1587／1607。
- **next**：push 未授權。
'''

ledger_add = '''
- **校勘補記·道藏萬曆年份**（2026-12-13）：`docs/道教研究/道藏通考.md` 的《萬曆續道藏》年份由「只記萬曆十五年（1587）」改為兩存「1587／1607」並標〔待核〕，正文、EN、時間軸、版本譜系、年表、來源注六處同步；`workspace/daozang/verify_quotes.py` 26 條全綠。重建站點僅保留 `daozang-tongkao.html`（doc_md 與 md 相等）與 `articles/index.html`（字數更新）兩檔，其餘版本串變動還原。push 未授權。
'''

with io.open('tasks/PROGRESS.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(progress_add)
with io.open('.harness/ledger.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(ledger_add)
print('appended')
