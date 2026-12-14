# -*- coding: utf-8 -*-
"""Record L.570 in governance / progress / ledger."""
import io

plan_add = '''

L.570（拼讀系列）· 2026-12-14 · 三十九品實測總表成篇與系列坐標補注

- **新增**：`docs/經學文獻/華嚴經細讀/華嚴經細讀_三十九品實測總表.md`——以本地 CBETA `T10n0279` TEI 為底，按 `<cb:div type="pin">` 切分，淨 CJK 統一計數，得全系列 **39 品 611,432 CJK**；含全品總表、對數篇幅譜 SVG、會次分布、長行／偈頌結構分類、極值與長尾、兩譯總量（六十 34 品 495,408，約 81.0%）、讀法五條、復算與未竟。
- **關鍵讀數**：最長入法界品 190,370（31.1%）、最短壽量品 298（0.05%），極差約 639 倍；中位 5,338、均值 15,678；前五品占 64.8%、最小二十品合計 9.3%；純長行 11 品；偈密度最高為三首偈讚品（每千 CJK 約 65–81 行）。
- **口徑說明**：卷次照 CBETA `<milestone unit="juan">` 實測，與坊間目錄偶異（如品21 CBETA 起於卷十九末，卷二十分標「之二」），兩存不裁；各品專篇舊記數字與淨口徑之差亦兩存並注。
- **系列總綱**：第 19–39 品「篇長」補實測（19 品以下不再空白）；§3.1 部號與品次漂移十五行訂正（原第二十七～三十九部實為第二十五～三十九部）；十迴向「全經最大」改「第二大（次於入法界品）」；新增 L.570 補記與總表入口。
- **各品專篇**：39 篇 §七數據層末各加「系列坐標」一則（本品淨 CJK、39 品位次、占比；舊記口徑不同者注明兩存）。
- **入站**：`standalone_articles.yaml` 增 `huayan-pin-metrics`（經論茶歇／huayan_xidu／order 3）；重建 `articles/huayan-pin-metrics.html`、39 品文章頁、`huayan-series-outline.html`、`articles/index.html`、`tabs/gap.html`、`data/huayan_nav.js`；其餘建站版本串變動已還原。
- **門禁**：`.harness/check.py` OK；39 品淨 CJK 合計與逐品累加一致；新頁 `doc_md` 與 md 逐字相等（22,289 字）。
- **未竟**：藏譯 `Toh 44` 未入表；四十華嚴未單列；六十逐品映射未作，僅列總量；標點與校勘異文之量未計。
- **授權邊界**：本地 commit；push 未授權。
'''

progress_add = '''

## L.570 · 拼读系列实测总表（2026-12-14）

- 新增《华严经细读·三十九品实测总表》：39 品、净 CJK 611,432；总表＋对数篇幅谱＋会次＋结构＋两译总量＋读法。
- 总纲第 19–39 品补实测篇长；§3.1 部号／品次订正 15 行；十回向「最大」改「第二大」。
- 39 篇专篇 §七 各加「系列坐标」一注（净 CJK、位次、占比；旧口径两存）。
- 注册 `huayan-pin-metrics`；重建新页、39 品文章页、总纲页、目录页、gap、huayan_nav。
- 门禁：harness OK；净 CJK 合计与逐品累加一致；新页 doc_md 与 md 相等。
- next：藏译／四十／六十逐品映射〔未竟〕；push 未授权。
'''

ledger_add = '''
- **L.570 拼读实测总表**（2026-12-14）：新增 `docs/经学文献/华严经细读/华严经细读_三十九品实测总表.md`——CBETA `T10n0279` 按品切分、净 CJK 统一口径，39 品合计 611,432；最长 39 品 190,370（31.1%），最短 31 品 298，前五品 64.8%，六十本 34 品 495,408（81.0%）。总纲补 19–39 品实测篇长、订正 §3.1 部号/品次 15 行；39 篇专篇 §七 各加系列坐标。注册 `huayan-pin-metrics`，重建 44 页。harness OK。push 未授权。
'''

with io.open('docs/工程治理/next-phase-plan.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(plan_add)
with io.open('tasks/PROGRESS.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(progress_add)
with io.open('.harness/ledger.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(ledger_add)
print('appended')
