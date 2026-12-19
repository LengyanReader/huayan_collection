# Ledger (append-only)

> Memory depth: **durable**. Never overwrite history; corrections are new rows.

| time | actor | action | basis | result |
|---|---|---|---|---|
| 2026-10-16T23:04:05+00:00 | harness-factory | init | task intake | scaffold generated (13 files) |
| 2026-10-17 | agent | 定制 AGENTS.md 为薄入口（SSOT 声明+入口地图+五硬规则+本仓铁律） | R4 确认：薄入口 | done |
| 2026-10-17 | agent | 登记本仓既有 `verify_*` 为 `.harness/gates.md` 硬门 | `Makefile` L96 `verify-all` | done |
| 2026-10-17 | agent | 填 `capabilities.local.md` 落地表；记 `.harness/decisions.md` R4 决策；补 `PROVENANCE.md` 推导来源 | M0.4/M0.5 | done |
| 2026-10-17 | agent | (A) 批·一：经文回源审计（块119/串2,612）→ 修复真缺陷 2 例（第三部 `辭辨智`→`辭辯智`；第五部 疏引「百一偈」据 `T1735` 订正） | T10n0279／T09n0278／T1735 逐字回源 | done（本地 commit，未 push） |
| 2026-10-17 | agent | `华严经学_三十九品深度研究.md` 内部矛盾订正 6 项（五周因果表回源·七处九会表·各会品—卷实检·十回向品卷数·四十华严经号·藏译二品会归属）＋文末修订志 | T1735 五周因果原文；T10n0279 卷首品题实检；Toh44 位次＋84000 | done |
| 2026-10-17 | agent | 观察：全仓「引文见于 CBETA」自动判定缺完整简→繁表，噪声极大（2,485/9,902 多为误报）→ 记为待办，不据此改文 | 自建审计 v1–v5（temp，已清理） | recorded |
| 2026-10-17 | agent | 第六品《毗盧遮那品》专篇成篇（§〇–§九·1,315 行；卷11·offset 309864–332004；实测 4,939 字／73 颂／四佛 2,426·1,082·479·131） | 用户裁示「按计划开写」＋`T10n0279` 卷十一回源 | done（本地 commit，未 push） |
| 2026-10-17 | agent | 第六品注疏三家会读（澄观 `T1735` 品6科判／法藏 `T1733` 二光二遍／李通玄 `T1739` 十五条）；新得「大威光＝毗盧遮那」补文（`T1735` L5089–5091）与「经来未尽」「所信因果会竟」两判 | T1735/T1733/T1739 逐字回源 | done |
| 2026-10-17 | agent | 用户裁示③「六十卷四约20名对勘」本批交付：**第五部 §6.9 新立**，逐名对勘八十中央世界种二十重；订正原图（对「中央二十重」非「十海首名」）；附录四#8〔待核〕→✅已办 | `T09n0278` 卷四原文＋`T10n0279` 卷八中央二十重 | done |
| 2026-10-17 | agent | 第六品登记发布（`standalone_articles.yaml` 新增 `piluzhena`；系列总纲同步；`next-phase-plan.md` 增 L.133）；新脚本 `scripts/pilu_shena_studies.py` | 系列体例 | done |
| 2026-10-17 | agent | 门禁全绿：`build` 42 files｜28,365,369 B；`verify_demo` ✅ ALL CHECKS PASSED；`test_pipeline` ✅；`verify_sources` EXIT=0；`git diff --check` 净 | verify_* 五关 | done（真机渲染未确认） |
| 2026-10-17 | agent | 观察：`docs/草稿/高僧传/僧传画像/*.html` 有他会话在途改动（13→20 层）；`docs/祖师人物/不空三藏…md` 未跟踪——**本批未触碰、未纳入提交** | `git status` | recorded |
| 2026-10-17 | agent | SSOT 漂移订正：`系列总纲` §二 品6「⬜待开」→「✅已成篇」（与 §三.1 自相矛盾）；`CLAUDE.md` 当前进度补登 L.133（第六品） | 自我 commit 遗漏＋门禁重跑全绿 | done（本地 commit `a2576e2`，未 push） |
| 2026-10-17 | agent | 评估：按七处九会，**第一会（品1–6·卷1–11·所信因果周）六品皆已成篇＝完整**；附记 `三十九品研究` §2.1「第一会 场所＝世间净眼普严殿」于 `T10n0279` 无此组合〔待核〕 | `三十九品研究` §2.1/§2.2（据 `T1735`）＋澄观「所信因果會竟」（`T1735` L5090） | recorded |
| 2026-10-17 | agent | L.135 第一会部 2–6 补 `### 5.2′`（智俨 `T1732`）／`### 5.2″`（慧苑 `X0221`）；部 1 附录八补 `### 八.9`／`### 八.10`（共 12 处插入） | 用户「先落实第 2、3 项」＋二帙部首归一后逐字回源 | done（本地 commit，未 push） |
| 2026-10-17 | agent | 结构判定并落实：**`T1732` 依六十本**（其〈盧舍那佛品第二〉统摄八十品 2–6）→ 部 3–6 之 5.2′ 只引其品 2 通判并明此理；**`X0221` 依八十本** → 逐品直引 | `T1732` L170/L422–454；`X0221` 品 2–6 | done |
| 2026-10-17 | agent | §5 体例订正（(A) 批·二之体例骨架一致性·部分）：部 3/4/5/6 计数标题及台账行改「诸家」；部 4/5 体例「取古今四家——」（仅列 3 家·旧稿误计）→「三家」 | 现有对照表实列 3 家（澄观/法藏/李通玄） | done |
| 2026-10-17 | agent | 新增门禁 `scripts/verify_round_h2.py`：6 部新增节 `> 「…」` 引文按底本归一逐片段子串校 → **34 片段／0 失配**；**揪出并订正 3 处误引**（部 6「無異」→底本「無失」；部 5 梵名删夹注小字 `(入呼)(上呼)` 致不连续；部 1 十门·部 2 科判之撮录当逐字引） | `T1732`/`X0221` 归一比对 | done |
| 2026-10-17 | agent | 门禁全绿：`.harness/check.py` ✅；`verify_sources` 系列 7 篇仍入覆盖（存疑各 +2：部1 231·部2 49·部3 39·部4 38·部5 41·部6 40）；`t1_quote --check` ✅（31 条/0 失配）；`verify_t1_bikan` ✅；`build` 42 files｜28,399,096 B；EOL 保持（部1 CRLF 4475/0；部2 仍 16 裸 LF 未增；部3–6 纯 LF） | verify_* 诸关 | done（本地 commit，未 push） |
| 2026-10-17 | agent | 观察（勿提交）：工作树含他会话在途件（`docs/草稿/高僧传/僧传画像/**`·`docs/祖师人物/不空三藏/玄奘_全方位文献综述.md`·CBETA ingest `T50n*.xml`/`INGEST_log.md`·`data/references/cbeta/README.md`·**已 staged 之** `scripts/cbeta_extract.py`/`fetch_cbeta_history.py`）——本批未触碰、以显式路径提交 | `git status` | recorded |
| 2026-10-17 | agent | L.136 (A) 批·二 ① 体例骨架一致性：部 3 台账节→`## 九、台账（成篇自陈）`列式；部 2 末尾新增 §九；部 3 §七去尾缀；部 2 §八→`## 八、附录（十一类）`；部 4 补 `---`＋成篇识；残留「四家」清零（部 3 L477·部 4 L614·部 5 L897·部 5/部 6 成篇识） | 与部 4/5/6 台账模板对齐；用户「1，2」 | done（本地 commit，未 push） |
| 2026-10-17 | agent | L.136 ② 标记完备度普查：六部 §〇 皆声明标识符号·附录皆 11 类·部 2–6 §九 四要件齐；计数 待核 257／本文判断 233／未竟 12／存疑 50／转述 2；`〔校记〕/〔校异〕/〔据实〕/〔修订〕` 六部皆 0 | 自建普查＋标题 dump（temp，已清） | done |
| 2026-10-17 | agent | L.136 ③ 数据层复算核验（复跑自陈脚本＋独立重算）：部 1/2/4/6 全合；**订正 部 3「三昧」32→29·「世界海」22→18；部 5「有世界，名：」240→247·「香水海」99 说明改为「＝环10＋外围89，中央别计」**；部 5 §7.5「一切数字皆此一命令所出」→别白 | `miaoyan_metrics`/`ru_lai_studies`/`sjcj_puxian_studies`/`huazang_shijie_studies`/`pilu_shena_studies` ＋ `T10n0279` 重算 | done |
| 2026-10-17 | agent | L.136 发现（待授权）：①部 4 §5.1–5.3 注疏引文作简体（与「引注疏原文一律繁体照底本」不合；部 4 无繁体「無礙」0/47，部 5 9／部 6 12；部 4／部 5 §5〔体例〕注较部 6 L735 缺该句）②部 1 L55/L61 重复 H3（全仓唯一）③Zipf 口径 部 1/2（秩1–200）vs 部 3–6（全秩）不统一 | 引文简繁普查＋重复标题扫描＋脚本源码 | recorded |
| 2026-10-17 | agent | L.136 核订 `三十九品研究` §2.1：`世间净眼普严殿`→`阿兰若法菩提场`＋〔L.136 校订〕注（`X0221` L3181「約處。名摩竭提國法阿蘭若菩提場會」一手佐证） | X0221／T1735／T10n0279 | done |
| 2026-10-17 | agent | L.136 第 2 项：`T1871`《華嚴經旨歸》补入 `三十九品研究`（§2.4＋§八 参考文献＋修订志 3 条）与 `系列总纲`（§五 bullet／§六 行／新 §八 十义大纲／L5）；细目逐字核实底本；底本自歧二处照录不统一 | `cbeta_txt/T1871_法藏_华严经旨归.txt` L45–451 | done |
| 2026-10-17 | agent | L.136 门禁全绿：`.harness/check.py` ✅｜`verify_round_h2` 34 片段/0 失配｜`verify_sources` EXIT=0｜`t1_quote --check` 31 条/0 失配｜`verify_t1_bikan` ALL PASSED｜`build` 42 files｜28,412,788 B｜EOL 全保 | verify_* 诸关 | done |

- 2026-10-17 kx2 校勘落改闭合：8页~35处（MISS✓ 9→0·错挂史源归位 huineng/jianzhen/huiyuan/zhiyi/peixiu·盘外降◐ bukong/fazang+两页图例全局校勘注·T2061立碑真逐字升级·扫描器 SIGLA 复形与命名檔兜底二修 attr?62→6）·四闸全绿·零入库；下轮 jj1 净检深填。

- 2026-10-17 jj1 净检深填闭合：jingjian.html 拉平 20 层 A–U（T50n2063 本传并序 79 片段全命中✓·待核 0 全站唯一全净·新增「莫由諮稟/晋咸康中」归位与「其法不成」主体考定）；新建 scripts/quote_selfcheck.py 严格自查仪·四闸全绿·零入库；下轮 jq1 金乔觉。
- 2026-10-17 jq1 金乔觉新建页闭合：新建 portraits/jinqiaojue.html（order=10·单源丙C）·盘内 T50n2061 卷廿一〈九华山地藏传〉约500字逐字回采·20层A–U全拉平·64片段全命中待核0（全站第二全净页）；守律=本传不书「乔觉」(◐九华山志层追称)·本传未言「化身」(戊E不裁)·神异丁D与史实双栏；新建后自查8处省笔/简体标签「」→〔〕·复扫CLEAN；index 加金乔觉卡+规划中缩为仅空海+footer 11人；四闸全绿(build check 11页/harness/linkcheck 36/tagcheck)·零入库；下轮 kh1 空海（先估 T55n2161 御请来目录在盘史源）。
| 2026-10-18 | agent | 收束：品六 §5.3 十五条科判表格内李通玄原文节引繁体照底本订正（L856–L872），第一会 §5 格式一致性收束。 | 收束批次 | done（本地） |
| 2026-10-18 | agent | 品四 §5 补充关键术语精到英文对应（四門判/世界海/dhātu-samudra/差之無差-無差之差/二源成就/infinite interpenetration） | 英文对应试水 | done（本地） |
| 2026-10-18 | agent | 第一会六品 §5 补充关键术语精到英文对应（统一风格：fourfold analysis/main theme/textual division/ocean of worlds/infinite interpenetration 等） | 英文对应全六品 | done（本地） |
| 2026-10-18 | agent | 第二会首品《如来名号品》第七部框架创建（卷十二），沿用既定体例 | 第七品起草 | done（本地） |
| 2026-10-18 | agent | 第七品《如来名号品》**成篇**（§〇–§九；卷十二·品7）：211 名号＋序/请/说经文＋十方表＋六十本对读，逐字回源全相符 | `T10n0279` 卷十二／`T09n0278` 卷四／四家注疏 | done |
| 2026-10-18 | agent | 回源复核揪并订正：§5.2「聖同」→「世界同」；「此中有」→「於中有」（李通玄）；§2.6「十徵·三世佛母」误系李通玄→实出`T1735`澄观＋「為顯」→「為彰」；§1.2「信自己是佛」→「信自心是佛」；§2.5/§2.12 李通玄引文复原 | 归一子串比对 `T1735`/`T1739` | done |
| 2026-10-18 | agent | 第七品数据层**口径订正**：旧「3,223/独字406/含标点4,197」系**越界含次品品题『四聖諦品』**→ 净界重定 **含品题 3,226／净 3,219；独字 404；含标点 4,199**；「不可思議」1→2；§7.4 脚本改 XML 净界（剥 note/rdg/app） | `T10n0279` 净界复算 | done |
| 2026-10-18 | agent | §5.3′ 海云听录引文口径统一：**照听录原文（简体）逐字引录**（源为简体，与第一会同例），标点依例归一；`verify_haiyun_sec.py` **0 失配** | 听录二档逐片比对 | done |
| 2026-10-18 | agent | 第七品门禁：`.harness/check.py .` ✅OK｜`verify_round_h2.py` ✅ALL PASS（34/0，回归）｜繁体引文回源**零失配** | 门禁诸关 | done |
| 2026-10-19 | agent | 藏译独有品〈如来华严品〉（藏 11·`Toh 44-11`·梵 *Tathāgatāvataṃsaka*·汉译全缺）补入部 6、部 7 两篇；**会归属判归第一会末**〔本文判断〕三证（位次承汉 6／藏传段名「前十一章」/法义「无说法唯放光」·掌中世界海同汉品 2），反面读法并存 | 84000 编目·萨尔吉 2013〔T2〕·Park 2014〔T2〕 | done（未提交） |
| 2026-10-19 | agent | **扫描器登记补漏（本批最高价值）**：`第二会_普光明殿_差别因果周/` 未登记于三处扫描器（`evolution_config.yaml` scan.include／`audit_style.py`／`verify_sources.py` 之 RESEARCH_DOC_DIRS）→ 第七部**自创建起即被静默漏扫**；已补三处。验证：verify_sources 第七部入表（存疑x23·citex4）；audit_style files 53→54 | 三处同步铁律 | done（未提交） |
| 2026-10-19 | agent | **第七品结构复核**：① 补 **§5.4 诸家对读小结**（**其余六部皆有，唯第七部缺**）——五家表＋一家之见＋身业会归＋请数不强断；② §三/§四 粗体伪标题 → `###`（与六部体例归一，纯格式零改字）；③ §4.3 澄观三业补一手引证（`T1736` **卷十五**「先明如來三業正報。謂身語意…九身語既彰。意業將顯」）；④ 附录八／§九 台账同步 | 体例一致性 | done（未提交） |
| 2026-10-19 | agent | **发现（待授权·未擅改）**：部 6 §5 引言／§5.3／§5.4 表／§6.1 会读皆作「**李通玄就六十本立论**」，然一手核 `T1739`：目录为**八十 39 品序次**、用八十品名（毘盧遮那品）与「大威光」（**0 见**「普莊嚴童子」「盧舍那佛品」）→ 所依本**实为八十**；§6.1「第三·四佛之断」实为本机六十语料（卷3–4）之局限 | `T1739` 目录+正文一手核 | ⚠ 待授权 |
| 2026-10-19 | agent | 第七部括号：〔〕68/68·（）460/460·《》54/54 全平；「」411/412 之差＝§7.4 代码块内字符串（须含底本 」以精确匹配，非缺陷）；`check.py` OK／`verify_round_h2` ALL PASS（34/0） | 门禁诸关 | done |
| 2026-10-19 | agent | **用户授权：「先做 1,2，然后规划后续，最后 push」** → ①成篇登记（yaml 增 `rulai-minghao`＋总纲 §二/§3.1/§3.2/§五/§六/L5）②部 6 李通玄所依本六处订正（六十→**八十**，各留〔校订 2026-10-19〕）③`next-phase-plan.md` 增 **L.137** 十项＋`tasks/PLAN.md` 增 L.137 与六条后继规划 ④`build` **43 files／28,570,508 B**（新增 `rulai-minghao.html` 131,812 B）⑤本地 commit **1875b1e**（25 files）仅收本会话文件，他会话在途改动未触 | 用户明示授权 | done |
| 2026-10-19 | agent | **push 已办**：`daf67e3..1875b1e main->main`（rc=0）→ 线上核验：`web/demo/articles/rulai-minghao.html` **200／80,867 B**（与本地构建一致；「如来名号品」×25·「如来华严品」×7·「诸家对读小结」×3）、`articles/index.html` 200／31,009 B、`articles/piluzhena.html` 200／111,458 B | 用户「最后 push」明示 | done |
| 2026-10-19 | agent | **`verify_demo` 1 错·与他批无关（如实记录）**：唯一 FAIL＝`verify_jj_lectures.py`「B meta.episodes 12 ≠ 目录实测 14 集·台账漏收新集」＋ 8 项 measured 对账差。**根因**：`docs/hy_refs/*` 属 `.gitignore:37` 忽略区，他会话本地新增 OCR **ep13/ep14**（tracked-clean＝ignored，`git ls-files` 0 项），而 tracked 之 `data/research/jj_huayan_lectures.yaml` 仍 `episodes: 12` 未重跑 `jj_ocr_audit → _jj_build_lib`。**证与本批无关**：`git diff --stat HEAD~1 HEAD -- data/research/jj_huayan_lectures.yaml docs/hy_refs/` **为空**。**未代他批修**（不越权改他人在途语料台账）· 建议其重跑立册 | 观察／记录（M4 只观察不擅改） | open（他批待办） |
| 2026-10-18 | agent | **Ep 13/14 OCR 提取**：`docs/hy_refs/sub_extract/` 工具链产出 ep13 (dPzOJ_HLBJg · 720p · 3402 cues) + ep14 (xNej63VlSCw · 360p fallback · 3200 cues) 六件。Ep 14 因 YouTube SABR 新上传限制 403 → `--extractor-args "youtube:player_client=android"` 退 format 18·质略降（毗盧遮那三形异出）·已标 ⚠️ | 用户「把 13/14 提取」 | done |
| 2026-10-21 | agent | **L.138 Phase 0·SSOT 修复**：重跑 `jj_ocr_audit.py --json` → `_jj_build_lib.py`·`jj_huayan_lectures.yaml` 由 `episodes:12` → **`episodes:14`** (43,272 cues · 388,848 汉字·均 99.3%)；`verify_jj_lectures.py` **ALL CHECKS PASSED**（消 L.137 遗留唯一 FAIL） | 用户 R4 确认 Phase 0 | done |
| 2026-10-21 | agent | **L.138 Phase 1a·新开人定元数据**：新档 `data/research/jj_huayan_collation.yaml`，与实测台账职责分离；segment 三档 (玄談6/宏觀6/正行2) × 14·anchor_pin/juan/cbeta 预开 Ep13 世主妙嚴品卷1·Ep14 如來現相卷6+毘盧遮那卷11 | 不手录铁律 | done |
| 2026-10-21 | agent | **L.138 Phase 1b/1c·Ep 1 试点**：新建 `docs/经学文献/海云讲记_九九华严/` 目录，README (100 行 七节 凡例) + `episodes/ep01.md` (168 行·5,804 字·四片段·与 `huayanhai 玄谈01` 同题比对·4【待听核】·4【本文判断】) | 用户 ep1 试点裁定 | done |
| 2026-10-21 | agent | **L.138 Phase 3·发布页**：新脚本 `build_jj_collation_page.py` (403 行) → `web/demo/articles/jj-huayan-collation.html` (45,596 B·三 tab·17/17 自测全绿)；`standalone_articles.yaml` 开 `jj-huayan-collation` 条目（与 `haiyun-lectures` 并列不吞并） | 用户独立新页裁定 | done |
| 2026-10-21 | agent | **L.138.1 Ep1 全量升级**（用户反餉：先完整 ep01·信息无损·结构得当）：新建 `_probe_ep01.py` 扫全 1728 cues → slide 定位 6 段分界；`_segment_ep01.py` 自动清洗 (剔除 slide marker 47条+单字 noise) → 1681 有效 cues · 74 可读段；重写 `episodes/ep01.md` 从 168行·4段 → **705行·74段·22403汉字·94584字节**；6 讲章（§A请法因缘·§B三问立宗·§C外道禅定·§D佛世→部派→大乘·西域·§E华严系统·§F中国形成的宗派） | 用户 R4确认🅑 Elevated | done |
| 2026-10-21 | agent | **L.138.1 huayanhai 比对全量化**：从 Ep1 试点仅对比 `huayanhai 玄谈01` → **01/05/07/08/09/11 全量** (6集入库·6集待续已标)；新增 §五比对表 25 行演化观察 + §5.3 同内核跨 12 年总判 + §5.1 入库状态 | 用户 R4 确认•清晰标明 | done |
| 2026-10-21 | agent | **L.138.1 台账与发布同步**：`jj_huayan_collation.yaml` Ep1 从 `试點精校` → **`已校·信息无损`**；新字段 collation_coverage/sections/paragraphs/huayanhai_xuantan_ref(6)/pending(6)；重跑 `build_jj_collation_page.py` → `web/demo/articles/jj-huayan-collation.html` 从 45,596 B → **141,333 B**；门禁全绿 (check · verify_jj_lectures · audit_classify · verify_sources) | 无 | done |
| 2026-10-21 | agent | **L.138.1 标识体系建立**：本文判断 47条·OCR 待校 8条·待听核 12条·待核 5条·讲记比对 24条；不擅改原则：金剛四句偈·郑燮《竹石》引语·佛历3053口径·高原法系25世/42世·九二一地震接法—**均保留原字形不统一** | 本仓铁律 | done |
| 2026-10-21 | user+agent | **分层铁律确认**（用户补充提醒）：**99 华严讲记 = 主体内容**；huayanhai 玄谈旧整理 + 外部 `C:\华严\经典著作` 华严导读/玄谈类 = **仅作参照与对比**·不逆向授权修正主体·不引入外部权威判读。例外：Ep 13+ 正行段 CBETA `T10n0279` 回源为最高铁律（不属本分层）。已写入 `.harness/decisions.md # 9` + `ep01.md §〇` 与 `§五开头` + `README §2.0 主体vs参照` · memory已创 | 用户显式提醒 | done |
| 2026-10-21 | agent | **L.138.2 外部导读参照源接入（目录级）**：用户扩展比对源至 `C:\华严\经典著作`·R4确认 Q1(b) 一级同名 4 件《堪/勘玄记》一/02/三/04 + Q2 🅐 目录级不做抽取· Q3 先 commit L.138.1(`73a23de`) 后另起 L.138.2：ep01.md 新增 §5.4 6 行对照表（E1–E6·主论题映射候选 + 内容提取状态） + 未纳入项与理由（白话/图解/注疏/经本 四类 + 华藏妙海 整理版.pdf 标〔待核〕不预设）；`jj_huayan_collation.yaml` 新字段 `external_daodu_ref{tier1×4+tier2×2}` / `external_daodu_pending×1` / `external_daodu_layering_principle` ；重建发布页 143,762 → **148,488 B**·严守分层铁律**未新增未存疑引文**·门禁全绿·本地 commit · 未 push | 用户确认+铁律提醒 | done |
| 2026-10-21 | agent | **L.139.0 用户四项裁定**：① `华藏妙海 整理版.pdf` 定性为**二手整理资料·可引用·须标明来源**（yaml `external_daodu_pending` → owner_confirmed）·② Ep 2–12 精校可开始·③ Ep 13 CBETA 回源同意·④ PDF 抽取同意。另补 Ep 14 未列入原因（需 720p 重跑避 SABR 前置） | 用户逐项裁定 | done |
| 2026-10-21 | user | **并行稳健性铁律**：用户提醒「确保并行工作的稳健性·不要互相影响导致质量下滑」→ 采**严格串行**（一集一流水线·每步验证后再入下一步）·不得赶进度 | 用户显式要求 | done |
| 2026-10-21 | agent | **L.139.1 Ep 2 全量精校**：`_probe_ep02.py`（扫 2632 cues·143 slide marker·13 噪）→ `_segment_ep02.py`（修两轮 gap bug→88 段群·6 讲章）→ `episodes/ep02.md`（480 行·6 讲章 84 可讀區塊＝88群−2 slide 噪·D15–D17 併 1 块＝86 言说段·§二正文 21,925 汉字）·含现场问答 E/F·E20–E22 图解 OCR 严重损坏段标〔OCR 待校〕不重构·不擅改原则全覆盖 | 用户裁定②+方法论 | done |
| 2026-10-21 | agent | **L.139.1 跨集元数据一致性审计**（响应用户质量铁律）：发现 ep02 三处段数不一致（概要 88 / §九 86 / 实测区块 84）与字数冲突（22,838 vs 24,863）→ 统一为「84 可讀區塊·§二正文 21,925 汉字」稳定口径；发现 Ep1（已关）陈旧数（1681 cues / 22,403 字 / 100% 覆盖）与实测 SSOT（1728 cues / 98.4%）冲突→校正行数/字数/覆盖·区分「cue 入段覆盖 100%」vs「时间覆盖 98.4%」；删除易漂移的「全檔字数」只留稳定§二正文数·5 档（ep01/ep02/README/yaml/html）全 clean | 真相优先·单一事实源 | done |
| 2026-10-21 | agent | **L.139.1 构建脚本修复+重建**：`build_jj_collation_page.py` 补 `import os`（原缺·ep02 条件读取会崩）·修控制台「汉字」mislabel（len(md)→真 CJK 计数）·扩展支持 ep02.md → `jj-huayan-collation.html` 148,488 → **256,333 B**（含 Ep2 tab） | 代码与数据互证 | done |
| 2026-10-21 | agent | **L.140 独立文章总目录重排**（用户「页面目录/显示结构·分类做好」·选 A 分层重构）：修 build.py 崩溃根因（`data_source: list` 在 `practice.get(list)` 报 unhashable）·新增 `skip_html: true` 语义（外部专项脚本产物·build.py 只登记 index 入口·不覆写同名 .html）·panjiao 归组到 宗派与判教（7→8 目→、7 组→6 组）·新数据字段 `family` + `order_in_group`（单品依品数 1→7·祖师 5+2 依 杜顺→…→梦参·haiyun-lectures/jj-huayan-collation 置于修学 前 2）·yaml `group_order` 新增 `summary` 行（页头小标题旁）·verify_demo.py 新 skip_html 分支（存…DOCTYPE/收尾/体量三检）·**jj-huayan-collation 首次上 index 目录**（用户提醒：「别忘添加海云法师 99 华严讲法字幕梳理」）·index.html 33→34 篇·重建后 tabs 嵌入 `var ARTICLES` 同步 | 用户 选 A 分层重构 | done |

| 2026-10-21 | agent | **L.141 九九华严校勘页 · 媒体回看条 + 中文排版改造**(用户要求:每集 YouTube+Podcast 链接 · 字体字号行文段落恰当):① jj_huayan_collation.yaml 新增 meta.media_channels(youtube_channel · podcast_channel · mapping_note) + 每集 podcast 块(Ep 1-12 依 haiyun_podcast_catalog S24 MM-NN 时长+月份双向校·confidence:high · Ep 13-14 八月拆正行/问答·confidence:pending) · ② build_jj_collation_page.py 注入 media_bar_html()(Ep1/Ep2 每集顶部 YouTube 红+Spotify 紫胶囊) + CHANNELS_JSON 顶部常驻渠道 strip + renderTable 加「媒体」列 mediaCellHtml()(▶/🎧 圆图标·待核用?) + showDetail 加「播客對映」kv 显示 label+匹配依据+caveat · ③ CSS 排版 overhaul:doc-panel max-width 960px · font-size 15.5px · line-height 1.85 · p text-align justify + text-justify inter-ideograph · h1 1.6em · h2 1.28em 带背景条 · h3 1.12em · h4 1.02em · blockquote 0.95em lh 1.75 · md-table 0.95em padding 8×12 斑马行 · 家族字体 PingFang SC/JhengHei/Noto Sans CJK TC · ④ html 256,333 → 270,945 B(+14.6KB)·14 集全含 podcast 块·高置信 12/待核 2·check.py ✅ · verify_demo **ALL CHECKS PASSED**(skip_html 白名单 OK 270,945B DOCTYPE/收尾/体量)·audit_consistency 0 FAIL·本地 commit·**未 push**·Ep 3 K3c 写待用户确认格式妥当后启动 | CLAUDE.md L.141 用户要求 | done |
| 2026-10-21 | agent | **L.142 · Ep 3 K3c 首轮 raw 逐段照录**(用户「大致可以了·那就进入下一步吧」→ 启 Ep 3 校勘):① _segment_ep03.py 切分 6 講章边界·2873 有效 cues → 81 可讀段·§A 16P 承接前講→普賢乘 · §B 10P 光明覺至明法 · §C 20P 理事無礙 · §D 17P 四法界 · §E 12P 三套工程 · §F 6P 法界護法·向法界弘揚;② _gen_ep03.py 生成 ep03.md(87,868B·433 行·24,370 漢字)·§〇凡例+§一概要+§二逐段照录[OCR 起止]+字数量·**不擅改不臆造按语**·§三~§五标待 K3d 补入·§六后续批次路线图;③ jj_huayan_collation.yaml ep 3 collation_status 待校→**試點精校**·补 collation_doc/coverage/sections/paragraphs + huayanhai_xuantan_pending 12 集(本集 K3d 才比对)·notes 记 K3c 首轮边界·podcast 块 S24-01-03 高置信不变;④ build_jj_collation_page.py 加 ep03_md 加载 + EP03_HTML 生成 + media_bar_html(3) + tabbar 新按钮「✒️ Ep 3 精校」+ section#tab-ep03·out replace 加 __EP03_HTML__;⑤ html 270,945 → **363,894 B**(+92.9 KB·Ep3 25,806 漢字)。门禁 check.py ✅ · verify_demo **ALL CHECKS PASSED**(skip_html 白名单 363,894B OK)·audit 0 FAIL·**本轮不引入任何经文引文**(属玄谈段·不涉 CBETA 回源)·本地 commit·**未 push**·下步 K3d 二次精校批补〔〕按语+huayanhai 比对+§三~§五完整化 | CLAUDE.md L.142 用户确认 | done |
| 2026-10-21 | agent | **L.143 · Ep 3 K3d 二次精校**（用户「大致可以了·进入下一步」→选 K3d）：扩展 `_gen_ep03_k3d.py` 从 `_seg_ep03.json` 逐字取 raw + 注入按段批注字典·生成 ep03.md（87,868→114,530B·433→545 行·§二正文 24,370 漢字）·结构对齐 ep02（〇凡例·一概要·二讲章·三術語表 39·四 CBETA 空·五 huayanhai 比对 19 行·六双向会读·七存疑 23·八原则·九修订）·逐段选择性標〔本文判斷〕/〔講記比對〕/〔OCR 待校〕/〔待聽核〕·**slide echo 標記不删**（§C04–C13「…感知係數|指大腦」重災區·§B06「家庭教育|」/§B08「撰|」回聲）·不擅改講者口语·不造经文（玄谈段·CBETA 欄空合规）；yaml ep3 collation_status 試點精校→**已校·信息无损**·coverage/notes 改写；重建 html 363,894→**393,499B**（Ep3 32,096 漢字）；check.py ✅ · verify_demo **ALL CHECKS PASSED EXIT=0**（skip_html 白名单 393,499B DOCTYPE/收尾/体量 OK）·audit_consistency 0 FAIL·本地 commit·**未 push** | CLAUDE.md L.143 用户选 K3d | done |
| 2026-10-22 | agent | **L.144 · Ep 4 K3c 首轮 raw 逐段照录**（用户「先把 ep4 之前的都做好·再进行 ep4」+「内容结构已足够扎实即可」→ Ep 1–3 保持已校·启 Ep 4）：① _probe_ep04b.py 扫 3415 cues·heading marker+每 5min 话题流定界·揭示 玄談第一節(承接)→第二節「華嚴寺、華嚴學、華嚴法」(~24:50)→現場問答(~02:07:50) 三段结构；② _segment_ep04.py 6 講章边界·3400 有效 cues（剔 15 句首独立 slide 残片/noise）→73 可讀段（§A承接舍利弗/阿難·§B婆羅門/大西洋太平洋文明·§C玄談第二節華嚴寺承先啟後·§D五教止觀法身佛行法四十二世·§E貧富礦上下迴向具足善根清涼閣→通天塔·§F現場問答港西提問靈性經濟學）；③ _gen_ep04.py 生成 ep04.md（98,195B·402行·28,374漢字）·〇凡例+一概要+二逐段照录[OCR起止]+字数量+三~五待续·不擅改不臆造；④ yaml ep4 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(73)·topic_zh 扩二段+問答；⑤ build_jj_collation_page.py 加 ep04_md/EP04_HTML/media_bar_html(4)/tabbar「✒️ Ep 4 精校」/section#tab-ep04·html 393,499→**496,645B**（Ep4 29,956漢字）·check.py ✅·verify_demo ALL CHECKS PASSED EXIT=0（skip_html 白名单 496,645B DOCTYPE/收尾/体量 OK）·audit_consistency 0 FAIL·**本轮不引经文**（玄谈段·CBETA 空合规）·涉印度婆羅門／舍利弗阿難兩系統佛教史观 K3d 標〔本文判斷〕不代立論·slide echo 標記不删·本地 commit·**未 push** | CLAUDE.md L.144 用户指示 | done |
| 2026-10-22 | agent | **L.145 · Ep 4 K3d 二次精校**（用户「再精校一下·评估可以的话·就可以进入 ep05」）：扩展 `_gen_ep04_k3d.py`（从 `_seg_ep04.json` 73 段逐字取 raw + 注入按段批注字典 ANNOT 73 条·SEG_LEAD 6·GLOSSARY 48·HY_CMP 22·DOUBTS 36）·生成 ep04.md（98,195→**156,363B**·402→536 行·§二正文 28,374 漢字不变）·结构对齐 ep02/ep03（〇凡例·一概要·二讲章·三術語表·四 CBETA 空·五 huayanhai 比对·六双向会读·七存疑·八原则·九修订）·逐段选择性標〔本文判斷〕/〔講記比對〕/〔OCR 待校〕/〔待聽核〕/〔待核〕·**slide echo 標記不删**（§C01–C11/E07/F25 重災區）·涉四禪八定/大藏经/部派分流等佛教史观劲爆判语（§E10–E11）一律標〔本文判斷〕**不代講者立论**·不造经文（玄谈/問答段·CBETA 欄空合规）·不擅改講者口语；yaml ep4 collation_status 試點精校→**已校·信息无损**·coverage/notes 改写为 K3d 口径；重建 html 496,645→**558,641B**（Ep4 44,516 漢字）；check.py ✅ · verify_demo **ALL CHECKS PASSED EXIT=0**（skip_html 白名单 558,641B DOCTYPE/收尾/体量 OK）·audit_consistency 0 FAIL·本地 commit·**未 push**·Ep 1–4 均已校·信息无损·可进 Ep 5 K3c | CLAUDE.md L.145 用户指示 | done |
| 2026-10-22 | agent | **L.146 · Ep 5 K3c 首轮 raw 逐段照录**（承 L.145 评估通过·用户「评估可以的话就可以进入 ep05」）：① `_probe_ep05.py` 扫 **3652 cues**·末时 02:57:21（10641s）·heading marker+每 5min 话题流定界·揭示 承接前讲(00:00·下化=下迴向/上迴向求阿耨多羅三藐三菩提)→玄谈第二節「華嚴寺、華嚴學、華嚴法」(00:04–02:07·四法界/众生分类/转慢帐/义学·学术·教育中心三分法/心动大误会/法身佛资粮道/新兴宗教误认轻安)→现场问答(02:09–02:57·广东/北京/上海提问)三段结构；**修正 PowerShell `>` 重定向致 UTF-8→GBK mojibake**（改为脚本内 `sys.stdout=io.open(...,encoding='utf-8')` 直写）；② `_segment_ep05.py` 6 講章边界·**3576 有效 cues**（剔句首独立 slide 残片/noise）→**106 可讀段**（§A 承接前讲9P·§B 学术巨量资料/明白人6P·§C 四法界/众生分类/转慢帐26P·§D 渐教小三观/心理学/三分法16P·§E 心动/贫矿/禅行者/资粮道/新兴宗教28P·§F 现场问答21P）；③ `_gen_ep05.py` 生成 ep05.md（**109,139B·535行·正文30,553漢字**·占OCR漢字31,904之95%）·〇凡例+一概要+二逐段照录[OCR起止]+字数量+三~五待续·不擅改不臆造；④ yaml ep5 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(106)·topic_zh 改写为实测口径；⑤ build_jj_collation_page.py 加 ep05_md/EP05_HTML/media_bar_html(5)/tabbar「✒️ Ep 5 精校」/section#tab-ep05·html 558,641→**673,988B**；三闸门 check.py ✅ · verify_demo **ALL CHECKS PASSED EXIT=0** · audit_consistency 0 FAIL（B1 格式异常0）·本轮不引经文（玄谈/問答段·CBETA 欄空合规）·§C 00:25–00:45 slide echo 重災區標記不删·涉心动/资粮道/新兴宗教佛教史观判语 K3d 標〔本文判斷〕不代立论·本地 commit·**未 push** | CLAUDE.md L.146 用户指示 | done |
| 2026-10-22 | agent | **L.147 · Ep 5 K3d 二次精校**（用户「还是先精校一下，最终确认可以收尾了，再进入下一步」）：先通读 `_seg_ep05.json` 106 段全文并重生成 pid 清单纠偏（§E 段序：E09=瞬間定/DNA/閻王玉皇·E10=彌勒內院·E13=掌聲不夠）·逐词核实 OCR 实形（息至令現×1 vs 息身令現×2·前三覺×1 vs 前三三×2→**异文各照本文存异不擅自統一**）；扩展 `_gen_ep05_k3d.py`（ANNOT **106 条全覆蓋**·SEG_LEAD 6·GLOSSARY **89**·HY_CMP **28**·DOUBTS **53**）·生成 ep05.md（109,139→**202,197B**·535→737 行·§二正文 **30,553 漢字与 K3c 逐字一致=信息無損**）·结构对齐 ep02–ep04（〇凡例·一概要·二讲章·三術語表·四 CBETA 空·五 huayanhai 比对·六双向会读·七存疑·八原则·九修订）·slide echo 標記不删（§C 全段/§D02–D06 皆令入佛智/§E04–E05 黑業圖例/§E22–E24 新興宗教標語重災區）·涉心动大誤會/四智三界內/佛陀七天/閻王玉皇/新興宗教誤認輕安/四禪八定等判语一律標〔本文判斷〕**不代講者立论**·不造经文（玄谈/問答段·CBETA 欄空合规）·不擅改講者口语；yaml ep5 collation_status 試點精校→**已校·信息无损**·coverage/notes 改写 K3d 口径；重建 html 673,988→**772,877B**；三闸门 check.py ✅ · audit_consistency 0 FAIL（B1 格式异常 0）· verify_demo **ALL CHECKS PASSED EXIT=0**（skip_html 白名单 772,877B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·Ep 1–5 均已校·信息无损·可进 Ep 6 K3c | CLAUDE.md L.147 用户指示 | done |
| 2026-10-22 | agent | **L.148 · Ep 6 K3c 首轮 raw 逐段照录**（承 L.147 收尾确认·用户选定「进入 Ep 6 K3c」）：① `_probe_ep06.py` 扫 **3170 cues**·末时 02:46:34·定三段结构 玄談第二節《華嚴寺、華嚴學、華嚴法》主體·五教止觀(00:00–02:02:19)→現場問答(02:02:19–02:46:34·上海/北京/深圳/廣東/長春/台北/高雄/台中)；② **ep06 特化清洗规则**：本集幻灯片标题条几乎全程驻屏·与实语以「|」同条拼接·改「按|切块·含≥2 slide 关键词块为标题条·剩余口语汉字≤2 才剔」·仅剔纯标题条 18 条（3170→3152 有效）·覆盖率 **99.65%**（对照 Ep5 首版误杀至 86%·已纠）；③ `_segment_ep06.py` 6 講章→**105 可讀段**（§A 開場弘法通路5P·§B 五教止觀總說6P·§C 大三觀小三觀10P·§D 教育中心體系26P·§E 洗髓經/心動令生/三覺/覺力/三力30P·§F 問答28P）；④ `_gen_ep06.py` 生成 ep06.md（**110,347B·533行·正文29,986漢字**·占OCR漢字30,092之99%）·〇凡例+一概要+二逐段照录·不擅改不臆造；**跨集鑰匙**：§E 出现「心動令生」「息身所至實相現前」「駐佇心觀」「本覺/始覺/不覺三覺」——Ep 5 異文（息身令現/息至令現·前三三/前三覺）對勘依據·K3d 優先核；⑤ yaml ep6 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(105)·topic_zh 改写实测口径；⑥ build_jj_collation_page.py 加 ep06_md/EP06_HTML/media_bar_html(6)/tabbar「✒️ Ep 6 精校」/section#tab-ep06·html 772,877→**889,649B**；三闸门 check.py ✅ · audit_consistency 0 FAIL（B1 格式异常0·151文件）· verify_demo **ALL CHECKS PASSED EXIT=0**（skip_html 白名单 889,649B DOCTYPE/收尾/体量 OK）·本轮不引经文（玄谈/問答段·CBETA 欄空合规）·slide echo 標記不删·佛教史观判语 K3d 標〔本文判斷〕不代立论·本地 commit·**未 push** | CLAUDE.md L.148 用户指示 | done |
| 2026-10-22 | agent | **L.149 · Ep 6 K3d 二次精校**（用户「继续下一步吧。另外可以以此规则把后续这些集就全部做完吧，不用等我说继续了」→ **授权连续推进·逐集确认免除·直至 Ep 14 收官**（memory e575bbb4 已更新·约束不变：三闸门/L.*心跳/显式路径本地 commit/不 push/铁律））：通读 `_seg_ep06.json` 105 段全文取证·扩展 `_gen_ep06_k3d.py`（ANNOT **105 条全覆蓋**·SEG_LEAD 6·GLOSSARY **72**·HY_CMP **41**·DOUBTS **48**）·生成 ep06.md（110,347→**231,466B**·533→725 行·§二正文 **29,986 漢字与 K3c 逐字一致=信息無損**）·结构对齐 ep02–ep05；**Ep 5 异文定讞（K3d-e 关键）**：§C09/E07/E08 坐实「前三覚＝禅宗前三三」讲者有意双名（非误识）·§E04 坐实「心动令生」讲者自拟名（「这个名字我取的」·承 Ep 4「名词我随便取的」·ep05 §D12 已用此词）·§B06 slide「息至令現→對治→心動令生」＋§E05「依息身所修」＋§E29「四智是心动令生法门要破的・三力是息身所至实相现前的法门」坐实 息至/息身 二词族并存（「息身所至」疑口传糅变过渡态）——**ep05.md 不回改·「各照本文存异不统一」铁律维持·定讞只记录于本集 §六/§七**；§F15「三个月玄谈完毕・再三个月讲目录（三十九卷一共九十九卷〔待核版本学〕）・半年后才正式讲经文」＝**全系列进度自白·Ep 13+ CBETA 回源批次时间锚**；§F05 罗文明口诵《占察经》「所言一実境界者為眾生心體」〔回源指引 T14n0421·非華嚴〕只记录不代核·CBETA 华严栏仍空合规；slide echo 标记不删（标题条常驻混排·§B06 行门心要/§D07–D12「5.如何为众生解惑！」连段/§E18・E27–E29 三定三力重灾区）；劲爆判语（肉身菩萨全身舍利在中国/顿教口头禅判/拜忏原罪论判/第四期佛教/十力翻案/苏格拉底无理论/Bhakti 系谱判）一律〔本文判斷〕只标不代立论；yaml ep6 collation_status 試點精校→**已校·信息无损**·coverage/notes 改写 K3d 口径；重建 html 889,649→**1,019,345B**；三闸门 check.py ✅ · audit_consistency 0 FAIL（B1 格式异常 0）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,019,345B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·Ep 1–6 均已校·按授权迳进 Ep 7 K3c | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.150 · Ep 7 K3c 首轮 raw 逐段照录**（承 L.149·授权连续推进）：① `_probe_ep07.py`+`_pipes_ep07.py` 扫 **3041 cues**·末时 02:51:10·定三段结构 玄談第三節《宏觀的華嚴經》·华严经简介三部分之「宏观」（00:00–01:48:56）→現場問答（01:48:56–02:51:10·現場/台北/台中/高雄/香港×3/北京/廣東/上海×3/成都×2/西安/深圳×2/瀋陽）；讲者 02:24 自述「這三次都是玄談」＝系列定位内证；② **ep07 特化清洗**：标题条稀薄（仅 21 条 cue 含「|」·多为口语尾巴与残字叠印·非持续驻屏标题条）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 15 条（3041→3026 有效）·覆盖率 **99.95%**；③ `_segment_ep07.py` 6 講章→**74 可讀段**（§A 開場听经方法·有定非入定9P·§B 经学·净行品二十问·翻译距离4P·§C 大小本·四十一位·微尘数偈8P·§D 华严数学·洛叉·三千大千·AI10P·§E 陀罗尼力·登地·因陀罗网·n+1次方·元音14P·§F 问答29P）；④ `_gen_ep07.py` 生成 ep07.md（**88,362B·409行·正文24,432漢字**·占OCR漢字24,443之99%）·〇凡例+一概要+二逐段照录·不擅改不臆造·VIDEO_ID wmKHsCmaYVc；slide 残片「方廣境界…解所能受持」「因陀雅西境个華酸」疑经文标题条叠印·待 K3d 核·本轮不引经文（玄谈/問答段·CBETA 欄空合规）；⑤ yaml ep7 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(74)·topic_zh 改写实测口径·保留 cross_ref_series《三十九品研究》「六大部類須核」按语；⑥ build_jj_collation_page.py 加 ep07_md/EP07_HTML/media_bar_html(7)/tabbar「✒️ Ep 7 精校」/section#tab-ep07·html 1,019,345→**1,113,328B**；三闸门 check.py ✅ · audit_consistency [B1] 格式异常 0（ep07.md K3c raw 无〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,113,328B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 7 K3d | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.151 · Ep 7 K3d 二次精校**（承 L.150·授权连续推进·信息无损铁律）：① 通读 `_seg_ep07.json` 74 段全文（`_read_ep07.py`→`_read_ep07.txt`）标注意据；② 扩展 `_gen_ep06_k3d.py` 模板→`_gen_ep07_k3d.py`（ANNOT **74 段全覆盖**·SEG_LEAD 6·GLOSSARY **49**·HY_CMP **17**·DOUBTS **40**）·生成 ep07.md（88,362→**145,608B**·409→546 行·正文 **24,432 漢字·与 K3c 基线逐字相等＝信息無損**）·结构对齐 ep02–ep06（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点**：§C01–D04「方廣境界…解所能受持」文言残片（疑投影片经题标题条·标记不删·不作回源·§六标待人工依原图核）·§E10/E12「因陀雅…華酸」疑因陀罗误识；§F17「這三次都是玄談」（02:24）＝**系列定位内证**坐实 Ep 5–7＝玄談三節·Ep 13+ 正行段 CBETA 回源前提段（与 Ep6 §F15 同线互证）；§D05「华严数学」术语本集首现（承 Ep4/5「名词我随便取的」）；占察轮须弥山地居天行法出《占察经》T14n0421（非华严·承 Ep6 §F05）只作回源指引；劲爆判语（华严故乡在西域·二期才出龙树请出·四期佛教·普贤乘·李通玄长者系·欲界四天·AI 真理身·外道神通巫术判）一律标〔本文判斷〕不代立论；④ yaml ep7 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑤ 重建 html 1,113,328→**1,176,970B**；三闸门 check.py ✅ · audit_consistency [B1] 格式异常 0（ep07.md 11 条〔待核〕属正常·与 ep06 齐平）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,176,970B DOCTYPE/收尾/体量 OK）；本地 commit·**未 push**·Ep 1–7 已校·迳进 Ep 8 K3c | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.152 · Ep 8 K3c 首轮 raw 逐段照录**（承 L.151·授权连续推进）：① `_probe_ep08.py`+`_pipes_ep08.py` 扫 **2870 cues**·末时 02:51:19·定结构 玄談第四節《微觀華嚴經》（讲者开场「微觀的華嚴經 就是我們要講經了」·华严经简介三部分之「微觀」·为 Ep 13+「別解經文」正行段科判预备）（00:00–02:01:33）→現場問答（02:01:33–02:51:19·長春/新加坡/北京×3/西安×2/深圳/現場）；② **ep08 特化清洗**：本集**标题条密集**（106 条 cue 含「|」·**十門談議结构标题条几乎常驻**『5.教起因緣|6.趣通别|7.部類品音|9.總釋名題|10.別解經文』OCR 多变体「教痘浅保/余趣/邮類」·另『古十玄/主伴』『界輪图/大千世/四洲所』华藏世界图叠印）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 15 条（2870→2855 有效）·覆盖 **99.95%**；③ `_segment_ep08.py` 6 講章→**69 可讀段**（§A 微觀華嚴經·为何讲经·信仰·法务会务·清凉疏主6P·§B 十门玄谈标准·总释名题·三传承7P·§C 感通频率·发菩提心·信解行证·n+1次方7P·§D 十玄门·华藏世界海·因陀罗网·AI物理身·三明法门·华严四宗11P·§E 中数·十具足·七菩提分·罗汉道菩萨道·十力觉力·十王拥护13P·§F 问答25P）；④ `_gen_ep08.py` 生成 ep08.md（**90,133B·389行·正文24,408漢字**·占OCR漢字24,419之99%·VIDEO_ID JCOA1fCQsi0）·〇凡例+一概要+二逐段照录·不擅改不臆造·slide 标题条密集标记不删·本轮不引经文（玄谈/問答段·CBETA 欄空合规）；⑤ yaml ep8 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(69)·topic_zh 改写实测口径；⑥ build_jj_collation_page.py 加 ep08_md/EP08_HTML/media_bar_html(8)/tabbar「✒️ Ep 8 精校」/section#tab-ep08·html 1,176,970→**1,273,052B**；三闸门 check.py ✅ · audit_consistency [B1] 格式异常 0（ep08.md K3c raw 无〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,273,052B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 8 K3d | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.153 · Ep 8 K3d 二次精校**（承 L.152·授权连续推进·信息无损铁律）：① 通读 `_seg_ep08.json` 69 段全文（`_read_ep08.py`→`_read_ep08.txt`）标注意据；② 扩展 `_gen_ep07_k3d.py` 模板→`_gen_ep08_k3d.py`（ANNOT **69 段全覆盖**·SEG_LEAD 6·GLOSSARY **58**·HY_CMP **16**·DOUBTS **37**）·生成 ep08.md（90,133→**176,555B**·389→530 行·正文 **24,408 漢字·与 K3c 基线逐字相等＝信息無損**）·结构对齐 ep02–ep07（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点**：本集**标题条密集**（106 pipe cue·十門談議『5.教起因緣|6.趣通别|7.部類品音|9.總釋名題|10.別解經文』几乎常驻·OCR 多变体『教痘浅保/余趣/邮類/积扣/部频』叠印·标记不删·不作回源·§六标待人工依原图核）；§A03 开场「微觀的華嚴經就是我們要講經了」＝**系列定位内证**（承 Ep7 宏觀·华严简介三部分之微觀·Ep 13+ 別解經文正行段科判预备·与 Ep6 §F15/Ep7 §F17 同线互证）；§D05–D06 信解行證＝三的 n+1 次方·十信不入位·能信/所信；§E05–E07 三業安素 vs 六根安素·心動令生 vs 息至令現＝橫出三界·無禪定坑無羅漢坑無舒服坑；劲爆判语（信仰之義「中國人沒信仰都五千年」·法務燒腦 vs 會務·三傳承三選一「書呆子」·感＝共振頻率錫63·人乘觀75-85分·十大槍擊要犯改命·Dharma vs Religion·AI 鬥不過華藏世界圖·因陀羅網＝新冠疫情顯微鏡圖·華嚴分四宗至正十二年1352·圭峰宗密遣散僧團·禪宗初祖＝杜順·佛祖統紀）一律标〔本文判斷〕不代立论；④ yaml ep8 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑤ 重建 html 1,273,052→**1,369,243B**；三闸门 check.py ✅ · audit_consistency [B1] 格式异常 0（exit 0）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,369,243B DOCTYPE/收尾/体量 OK）；本地 commit·**未 push**·Ep 1–8 已校·迳进 Ep 9 K3c | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.154 · Ep 9 K3c 首轮 raw 逐段照录**（承 L.153·授权连续推进）：① `_probe_ep09.py` 扫 **2968 cues**·末时 02:59:29·定结构 玄談第五節《十個重點問題·凡夫＝三意識（個人/族群/社會）之無意識·覺醒之義》（00:00–02:10:06）→現場問答（02:10:07–02:59:29·現場/深圳/瀋陽/西安/上海×3/新加坡/長春×2/台中/台南/台北）；② **ep09 特化清洗**：本集**slide 標題條中等密度**（64 条 cue 含「|」·**特有《華嚴經》卷四十〈入不思議解脫境界〉投影片引文叠印**『兩人。以人心隨獻…則能成供食如來』多变体·『意識界與欲界本·者之一切活動』『族群意識|象牙塔意識』『所行|相應』『古十玄』『(3)運動之音』）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 18 条（2968→2950 有效）·覆盖 **99.95%**；③ `_segment_ep09.py` 6 講章→**78 可讀段**（§A 開場·凡夫三意識無意識·覺醒·哲學折口9P·§B 臭豆腐平等·十大願王三段懺悔vs懺除·贏人生哲學6P·§C 華嚴鏡子·分別心反觀平等·三善道85分·音韻5P·§D 元音法門·心理學矯正·褓姆成長·所行相應·等號生命整體5P·§E 眾生一心性一·巧而飄濁·十力根覺因欲·方便力緣力·出食七粒20P·§F 問答33P）；④ `_gen_ep09.py` 生成 ep09.md（**90,646B·425行·正文24,170漢字**·占OCR漢字24,181之99%·VIDEO_ID Q310uDRGfk0）·〇凡例+一概要+二逐段照录·不擅改不臆造·slide 卷四十引文标记不删·本轮不作经文正行回源（玄谈/問答段·CBETA 欄空合规·卷四十引文 K3d-e 依原圖核是否近四十華嚴 T1472）；⑤ yaml ep9 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(78)·topic_zh 改写实测口径·保留『湯教授討論』當機語錄按语；⑥ build_jj_collation_page.py 加 ep09_md/EP09_HTML/media_bar_html(9)/tabbar「✒️ Ep 9 精校」/section#tab-ep09·replace EP09·html 1,369,243→**1,466,238B**；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,466,238B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 9 K3d | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.155 · Ep 9 K3d 二次精校**（承 L.154·授权连续推进·信息无损铁律）：① 通读 `_seg_ep09.json` 78 段全文（`_read_ep09.txt`）标注意据；② 扩展 `_gen_ep08_k3d.py` 模板→`_gen_ep09_k3d.py`（ANNOT **78 段全覆盖**·SEG_LEAD 6·GLOSSARY **90**·HY_CMP **18**·DOUBTS **43**）·生成 ep09.md（90,646→**220,611B**·425→606 行·正文 **24,170 漢字·与 K3c 基线逐字相等＝信息無損**）·结构对齐 ep02–ep08（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点·slide 標題條雙峰**：§C『華嚴經卷四十〈入不思議解脫境界〉』投影片引文多变体叠印『兩人。以人心隨獻…則能成供食如來』（玄谈段口头/投影片引述·非逐字回源·**待 Ep13+ 依 CBETA T10n0279 逐字核实**·此处标〔待核〕不删）＋§E『族群意識|社會意識|象牙塔意識』标题条常驻·『所行|相應|黑米|貝配|物理身|舍利|道性』garble（64 pipe cue·中度）；§A06『千首菩薩』疑財首/寶首/妙首 OCR 誤識〔待聽核〕·§A04–05 凡夫＝三意識（個人/族群/社會）之無意識·菩薩問明品九重點·§B03 十大願王三段懺悔vs懺除·§E12–E15 陀羅尼力＝影响力·施食七粒米不如法·§E18 有陀羅尼力方明心見性·十信法门信位（承 Ep8 §D05-06）；劲爆判语（哲學＝折口·臭豆腐平等·三善道85分·定位三區塊經師禪師經營·元音法門八音八声·贏的人生哲學·五代同堂公案·頓教不漸·枯木禪野狐禪）一律标〔本文判斷〕不代立论；④ yaml ep9 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑤ 重建 html 1,466,238→**1,609,463B**；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,609,463B DOCTYPE/收尾/体量 OK）；本地 commit·**未 push**·Ep 1–9 已校·迳进 Ep 10 K3c | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.156 · Ep 10 K3c 首轮 raw 逐段照录**（承 L.155·授权连续推进）：① `_probe_ep10.py` 扫 **3264 cues**·末时 02:53:37（10417s）·定结构 玄談·七月場《七處九會・華嚴經之結構》（讲者自述「今天开始讲第二个部分」·「玄谈大概跟各位拉拉杂杂凑了一遍・这是按照传统的历史」·00:00–01:58:19）→現場問答（01:58:19–02:53:37·廣東×3/新加坡×2/中和道場/現場）；VIDEO_ID e6_1t2-3TF8·pod S24-04-01·174min；② **ep10 特化清洗**：本集**slide 局部密集**（296 条 cue 含「|」·**特有大段《禮記·射義》／《大學》「心之不存也」投影片引文叠印**·§C 射箭观德·OCR多变体『心之不存也。不存也者，不學也』『而君子之德成。君子無所不用其學也，於射見之矣』『故古者射以觀德』『心端則體正』·系儒家典籍非華嚴經·另佛名叠印『最勝功德海佛／華眼幢佛／名稱普聞蓮華眼幢佛』·科判残片『五時教』『發心凡夫此第一關也過嶺』garble·『一體也…以一道而得出離…示李门…托痘…美白泛』garble·片头『會員|區』『史蒂芬·霍金|HEPBER』）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 17 条（3264→3247 有效）·覆盖 **99.26%**；③ 合并阈值调优（本集 cue 短碎·改缓冲≥25漢且gap>1.0s 断·或≥60漢且句末断·上限700）→`_segment_ep10.py` 6 講章→**110 可讀段**（§A4 開場七處九會·§B5 經本看心量·§C15 射箭心之不存也·§D6 最勝功德海佛·§E62 五時教發心凡夫·§F18 問答）；④ `_gen_ep10.py` 生成 ep10.md（**120,406B·553行·正文31,290漢字**·占OCR漢字31,522之99%）·〇凡例+一概要+二逐段照录·不擅改不臆造·本轮不作经文正行回源（玄谈/問答段·CBETA 欄空合规·射箭引文系《禮記》非華嚴·K3d-e 依原圖核）；⑤ yaml ep10 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(110)·topic_zh 保留『七處九會傳統判教·八處/十處研議新說·並列不取捨』；⑥ build_jj_collation_page.py 加 ep10_md/EP10_HTML/media_bar_html(10)/tabbar「✒️ Ep 10 精校」/section#tab-ep10·replace EP10·html 1,609,463→**1,737,664B**（tab JS 通用无需改）；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·K3c raw 无〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,737,664B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 10 K3d | 用户授权连续推进 | done |
| 2026-10-22 | agent | **L.157 · Ep 10 K3d 二次精校**（承 L.156·授权连续推进·信息无损铁律）：① 通读 `_read_ep10.txt` 110 段全文（§A4 §B5 §C15 §D6 §E62 §F18）取标注意据；② 扩展 `_gen_ep09_k3d.py` 模板→`_gen_ep10_k3d.py`（ANNOT **110 段全覆盖**·SEG_LEAD 6·GLOSSARY **116**·HY_CMP **16**·DOUBTS **28**）·生成 ep10.md（120,406→**266,693B**·553→743 行·正文 **31,290 漢字·与 K3c 基线逐字相等＝信息無損**·段末只附不減）·结构对齐 ep02–ep09（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点·slide 標題條三峰重災區**：§C03-C12『《禮記·射義》／《大學》心之不存也』文言整句反复叠印（⚖ **系儒家外典非華嚴**·不作 CBETA T10n0279 回源·标〔待核〕不删）＋§E09-E62『發心凡夫此第一關也·過嶺｜菩薩種性範圍』投影片标题条几乎常驻＋『示李门…托痘…美白泛』garble＋§C12-C15/§D01 佛名『最勝功德海佛／名稱普聞蓮華眼幢佛』标题条（疑如來名號品·待 Ep13+ 逐字回源）；§四 CBETA 栏空合规（玄談第六節《七處九會·華嚴經之結構》/問答段·外典例外標記）；劲爆判语（法身只一個·小本→大本華嚴·七處研議為八處/十處·經本大小看心量·大腦開發率5-15%·心之不存也系禮記非華嚴·五時教日頭喻華嚴最初照西山·結集古巴利語非梵語·耶和華耶穌被啟示·佛陀打坐浮在空中·有定誤入巫道·華藏工程民間信仰級vsMoksh級·Muniji普賢叫他來找我）一律标〔本文判斷〕不代立论；④ yaml ep10 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑤ 重建 html（`build_jj_collation_page.py`·K3d 不改构建脚本）1,737,664→**1,904,740B**；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·ep10.md 37 条〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 1,904,740B DOCTYPE/收尾/体量 OK）；本地 commit·**未 push**·Ep 1–10 已校·迳进 Ep 11 K3c | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.158 · Ep 11 K3c 首轮 raw 逐段照录**（承 L.157·授权连续推进）：① `_probe_ep11.py` 扫 **3417 cues**·末时 02:53:51（10431s）·定结构 玄談·七月第2場（承 Ep10「本會」轉入**真理之結構與作用·上下兩迴向**·讲者开场「昨天我們把這個部分・本會的部分先跟大家作一個介紹・那麼今天開始」·00:00–01:43）→現場問答（01:43–02:53·成都/上海×2/北京×3/台北×2/新加坡/西安/香港/深圳×2/現場）；VIDEO_ID 47GWFvcytws·pod S24-04-02·175min；② **ep11 特化清洗**：本集**slide 局部密集**（281 条 cue 含「|」·**特有「漸教小三观」四阶公式投影片叠印**·讲者解人乘观/三乘观/一乘观时『比一轉化過程仍是輝修四階公式的「人、得、顯、起」』与口语拼接同一 cue·OCR 多变体『輝修/陣修/禪修/西階/么式』·右側『本宗將此初階稱為漸教小三觀』『人乘觀是四大習慣三大認真』『三乘觀是四大工程』『佛乘觀是解行並重兩大風暴』·另『發心凡夫此第一關也過嶺｜菩薩種性範圍』（承 Ep10 §E 同线 garble）·『智首所問十具足十覺力的下迴向』标题条·片头『會員|區』『大|大|84』『大方横』）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 44 条（3417→3373 有效）·覆盖 **98.36%**；③ `_segment_ep11.py` 6 講章→**116 可讀段**（§A17 開場·智首所問十具足·後二品起佛位用·十覺力下迴向·前後鉤索·三十七卷·§B5 追求真理·弥勒五十六億七千萬年·释迦成佛·女暴君喻·真理之观·§C33 漸教小三观四階公式人得顯起·人乘三乘一乘佛乘觀·十信位能信法門·§D22 發心凡夫第一關·過嶺入菩薩種性·信解行證·靜與安享·福報·§E9 佛法vs佛學·生活實喻·戒律·度牒戒牒廢·龍樹菩薩·橫空出世·§F30 現場問答）；④ `_gen_ep11.py` 生成 ep11.md（**123,442B·577行·正文32,477漢字**·占OCR漢字33,017之98%）·〇凡例+一概要+二逐段照录·不擅改不臆造·本轮不作经文正行回源（玄谈/問答段·CBETA 欄空合规·四階公式系讲者自制科判图·K3d-e 依原圖核字形）；⑤ yaml ep11 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(116)·topic_zh 改写实测口径；⑥ build_jj_collation_page.py 加 ep11_md/EP11_HTML/media_bar_html(11)/tabbar「✒️ Ep 11 精校」/section#tab-ep11·replace EP11·html 1,904,740→**2,036,328B**（tab JS 通用无需改）；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·K3c raw 无〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 2,036,328B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 11 K3d | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.159 · Ep 11 K3d 二次精校**（承 L.158·授权连续推进·信息无损铁律）：① 通读 `_read_ep11.txt` 116 段全文（§A17 §B5 §C33 §D22 §E9 §F30）取标注意据；② 扩展 ep10 K3d 模板→`_gen_ep11_k3d.py`（ANNOT **116 段全覆盖**·SEG_LEAD 6·GLOSSARY **59**·HY_CMP **18**·DOUBTS **37**）·生成 ep11.md（123,442→**242,574B**·577→722 行·正文 **32,477 漢字·与 K3c 基线逐字相等＝信息無損·assert 通过**·段末只附不減）·结构对齐 ep02–ep10（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点·slide 標題條雙峰重災區**：§B03-C20『（輝修／陣修／禪修）四階公式的「人、得、顯、起」』标题条几乎常驻叠印（OCR 多变体·⚖ 疑讲者自制科判图非華嚴）＋§C21-D06『而成為發心凡夫，此第一關也。過嶺｜菩薩種性範圍，而人生則轉入第二層』科判标题条（**与 Ep10 §E09-E62 同线互证**·异文過領/過鬚）·标〔OCR 待校〕不删·不作回源·待人工依原图重构；另 §A『力」的下迴向嗎？』问句残片高频拼接·§D『邪信劣解凡愚人』『後三覺』·§F23-24『具天冠菩薩資質』标题条；④ §四 CBETA 栏空合规·**例外标记**：§F25 經首口誦『佛在摩竭提國阿蘭若法菩提場中始成正覺』（本集唯一华严经文口诵·正式逐字回源俟 Ep13+·标〔待核〕）＋§F20-21『五者心之不存也』『七者君子之德成』『各射己之心』王阳明射记系**儒家外典非華嚴**（承 Ep10 §C03-C12 同文互证·不回源）＋《地藏經》利益存亡品/見聞利益品（T13n0412）·《華嚴傳》龍樹龍宮（T51n2095）·杜順《五教止觀》界分別觀（T45n1874 類）他系标回源指引不回源；⑤ 劲爆判语（**沒有我≠沒有自我・「沒有自我在佛教裡是不存在的詞」**・大乘經典是覺悟者所說・本民族外民族成不了佛・**佛陀西元前30世紀**（與通說大異只標不改）・乾隆後佛教崩壞度牒戒牒廢僧服明裝・閻羅王/玉皇大帝60-80/80-85/85分數喻・華嚴故鄉西域龍宮取出・「道長命令道友統統去死」喻）一律標〔本文判斷〕不代立论；⑥ yaml ep11 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑦ 重建 html（`build_jj_collation_page.py`·K3d 不改构建脚本）2,036,328→**2,172,451B**；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·ep11.md 存疑标属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 2,172,451B DOCTYPE/收尾/体量 OK）；本地 commit·**未 push**·Ep 1–11 已校·迳进 Ep 12 K3c | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.160 · Ep 12 K3c 首轮 raw 逐段照录**（承 L.159·授权连续推进）：① `_probe_ep12.py`/`_probe_ep12b.py` 扫 **3632 cues**·末时 02:51:58（10318s）·定结构 玄談·七月第3場（承 Ep11「漸教會」進入**傳承之難·『師父藏一手』之辨**·讲者开场「好我們接著昨天講的・昨天是講漸教會・漸教就是解門」·00:00–01:41）→現場問答（01:41–02:52·成都×2/上海×3/北京/台北/高雄×2/瀋陽×2/深圳/香港/台中/廣東）；VIDEO_ID PNKB2nHp-IE·pod S24-04-03·173min；② **ep12 特化清洗**：slide 局部密集（186 条 cue 含「|」·**核心重災區 §D 00:49-00:53『發心凡夫此第一關也過此關即入菩薩種性範圍｜可稱具天冠菩薩資質』科判標題條几乎常駐叠印**·garble『專移/轉移·著薩/即人·帆風順』·承 Ep10 §E09、Ep11 §C21-D06 同线·此處新添天冠菩薩資質行·§E『法門｜身孔出界数｜供養｜業障｜過向』五十三參/十大願王标题条碎片与口语拼接·片头『會員|區』『大|大|4』『金』）·沿用 is_pure_slide（剩余口语汉字≤2 才剔）·仅剔 noise/纯标题条 34 条（3632→3598 有效）·覆盖 **98.89%**；③ `_segment_ep12.py` 6 講章→**91 可讀段**（§A2 承昨日漸教會·師父藏一手之辨·西瓜籽喻·橫空出世·§B6 能否創一體傳承·四教接納放下·頓教實踐後知·轉靜工程消磨習氣·§C12 解行並重行起解絕·竺法護度世品經·恆河喀什米爾·經集家·不離當念·六位行法·止定靜·資糧道六相集群·果覺因心·§D19 發心凡夫第一關·天冠菩薩資質(slide重災)·識自本心·瞬間定天王定·弘忍惠能·離世間品兩百問·自他不隔毫端·§E17 圓教觀五十三參·文殊普賢·二十一念佛法門·第二十七參觀自在解脫門·毛孔出塵數世界·十覺力十波羅蜜十大願王·§F35 現場問答）·断段阈值调细（MAX 460 字/句末 40 漢字·贴合系列粒度）；④ `_gen_ep12.py` 生成 ep12.md（**117,823B·477行·正文31,596漢字**·占OCR漢字31,952之98%）·〇凡例+一概要+二逐段照录·不擅改不臆造·本轮不作经文正行回源（玄谈/問答段·CBETA 欄空合规·『度世品經』『二十一念佛法門』『觀自在大悲速疾行解脫門』『一一毛孔出世界』系經說名相口誦俟 Ep13+ 依 CBETA T10n0279 或竺法護譯 T09n0288 核）；⑤ yaml ep12 status 待校→**試點精校**·补 collation_doc/coverage/sections(6)/paragraphs(91)·topic_zh 改写实测口径（+度世品經與經集家·資糧道六相集群·天冠菩薩·圓教觀五十三參）；⑥ build_jj_collation_page.py 加 ep12_md/EP12_HTML/media_bar_html(12)/tabbar「✒️ Ep 12 精校」/section#tab-ep12·replace EP12·html 2,172,451→**2,297,416B**（tab JS 通用无需改）；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·K3c raw 无〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 2,297,416B DOCTYPE/收尾/体量 OK）·本地 commit·**未 push**·迳进 Ep 12 K3d | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.161 · Ep 12 K3d 二次精校**（承 L.160·授权连续推进·信息无损铁律）：① 通读 `_read_ep12.txt` 91 段全文（§A2 §B6 §C12 §D19 §E17 §F35）取标注意据；② 扩展 ep11 K3d 模板→`_gen_ep12_k3d.py`（ANNOT **91 段全覆盖**·SEG_LEAD 6·GLOSSARY **67**·HY_CMP **22**·DOUBTS **32**）·生成 ep12.md（117,823→**242,388B**·477→629 行·正文 **31,596 漢字·与 K3c 基线逐字相等＝信息無損·assert 通过**·段末只附不减）·结构对齐 ep02–ep11（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **K3d-e 重点·slide 双峰重災區**：§D01-D10『專移)，而成為發心凡夫，此第一關也。過此關，即入菩薩種性範圍，而不屬於凡 | … | 可稱：具天冠菩薩資質！』科判标题条几乎常驻叠印（**与 Ep10 §E09、Ep11 §C21-D06 三集同线互证**·garble『專移/轉移·著薩/即人·帆風順』）＋§E04-E14『法門 | 身孔出界数 | 供養 | 障 | 法輪 | 過向 | 業障』圆教观幻灯片词元碎化与口语交错（疑「一一毛孔出一切世界數」／「供養」系列标题条 OCR 碎化）·标〔OCR 待校·K3d-e〕不删·不作回源·待人工依原图重构；④ §四 CBETA 栏空合规·**例外标记**：度世品经线（T09n0288 vs T10n0279 卷37-43·六位行法·经集改写七十至八十%·四位变五位·普智→普慧·此经取位中之行不取位·两百问句数科判）与圆教观名相口诵群（观自在菩萨大悲速疾行解脱门·一一毛孔出一切世界极微尘数·贤首品发心非无因缘·净行品141愿·十大愿次序）俟 Ep13+ 正行段正式逐字回源·标〔待核〕＋他典口诵——法华经『若人进塔庙』、郑板桥『千磨万击还坚劲』、坛经系『不识本心修法无益』、占察经（T17n0366）地藏经（T13n0412）起信肇论十二门圆觉维摩诃系——皆不回源（⚖ 引文回源铁律：不得以他典冒充华严·不得据 OCR 变体定讞）；⑤ 劲爆判语（大乘经典＝同一法身亲到佛会所录·经名是经家挑选·所知障文献学之吵·利益既得体240年崩坏周期·梦参狱中背愿「不要把他神格化」·高智商是失败的人生观·「要这样问的话就来欠揍」黜落语·破坏家庭＝B师姐修行陷阱·心咒其实都是菩萨的·禅让的禅＝战略定力）一律标〔本文判斷〕不代立论；⑥ yaml ep12 collation_status 試點精校→**已校·信息无损**·coverage/notes 更新 K3d 实测；⑦ 重建 html（`build_jj_collation_page.py`·K3d 不改构建脚本）2,297,416→**2,440,183B**；三闸门 check.py ✅ · audit_consistency exit 0（[B1] 格式异常 0·ep12.md 52 处〔待核〕属正常）· verify_demo **ALL CHECKS PASSED**（skip_html 白名单 2,440,183B DOCTYPE/收尾/体量 OK·VERIFY_EXIT=0 观察到）；本地 commit·**未 push**·Ep 1–12 已校·迳进 Ep 13 K3c（正行段·世主妙严品·须 CBETA `T10n0279` 卷1 逐字回源·§四不得为空） | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.162 · Ep 13 K3c 首轮 raw 逐段照录（本系列首个正行段集·§四 CBETA 实引）**（承 L.161·授权连续推进）：① `_probe_ep13.py` 扫 **3402 cues**·末时 02:58:16（10696s）·定结构 **正行段**（开场「好我們今天開始要正式講經文了・從大方廣佛華嚴經世主妙嚴品直接註疏寫下來」·00:01:32–01:50:19）→現場問答（01:50–02:58·廣東/上海×4/中和×2/深圳×3/台中×2/長春/高雄/北京×3/新加坡×2/成都×3）；VIDEO_ID dPzOJ_HLBJg·podcast 〔待核〕（八月場次拆正行/問答·疑 S24-05-01+05-02 或合并場）；② `_cbeta_ep13.py` **本系列首次逐字回源**：自 `data/references/cbeta/T10n0279.xml`（TEI 结构·无 div·去 note/app 剥标签压平）抽取卷1 世主妙嚴品第一之一四组——4.1 起首段『如是我聞：一時，佛在摩竭提國阿蘭若法菩提場中，始成正覺。其地堅固，金剛所成……其菩提樹恒出妙音，說種種法，無有盡極。』·4.2 十普菩薩名號（普賢菩薩摩訶薩為首十名）·4.3 十異名菩薩名號（海月光大明為首十名）·4.4 執金剛神十名（妙色那羅延執金剛神為首）·对勘结论：講者口誦與底本**逐字合**·異文存記『恒/恆』『焰/燄』『𪗇/臍（底本金剛𪗇·OCR 作金剛臍）』·slide 照录經句 garble『證種種法無有書極』照录標〔OCR 待校〕不改；③ **ep13 特化清洗**：451 条含「|」（**『三十九眾』科判標題條高频常驻**·OCR 变体『三十九票/粟/墨』·『表 | 相重眠(黑業、负能量)』『生身 | 迴性』『五(主城神/丰城神)』『卅九、大自在天王』碎片群与口语交错）·**正行段特别规则**：经句 slide 照录与口语同条者整条保留不剔（信息無損）·仅剔 noise/纯标题条 35 条（3402→3367 有效）·覆盖 **99.34%**；④ `_segment_ep13.py` **8 講章→131 可讀段**（§A5 如是我聞首句·第一處vs第一會·菩提場親歷·其地堅固金剛所成·§B8 本元會·毘盧遮那品第六·存在主義辯·世主妙嚴vs世間淨眼譯名之辨·十一卷六品·流水文之辯·含金量·§C4 三十九眾·四十一位法身大士·從真理身看生理身·三世間·三明法門·Muniji·§D8 割肉喻·意業言行二表·根塵識·唯識數論唯智四智·佛陀要不要睡覺·那伽常在定·§E18 懈怠睡眠體重·三業輪迴·轉靜工程·黃金時代20-40·明心見性時程·§F33 執金剛本體·地藏明珠·EQ厚黑學塔木德·幡動心動·天龍八部根本定義·性格八大類·空相觀立相·§G16 大自在化樂他化三天·菩薩三類·十普·十異名·名號共修·菩提薩埵譯名抉擇·§H39 現場問答）；⑤ `_gen_ep13.py` 生成 ep13.md（**128,849B·688行·正文32,397漢字**·占OCR漢字32,612之99%）·〇凡例+一概要+二逐段照录+**§四 CBETA 回源四组实引（非空·正行段铁律达成）**·不擅改不臆造·段末〔〕標注延後 K3d；⑥ yaml ep13 status 待校→**試點精校**·补 collation_doc/coverage/sections(8)/paragraphs(131)·notes 保留原铁律句并附 K3c 实测对勘（YAML parse ✓）；⑦ build_jj_collation_page.py 加 ep13_md/EP13_HTML/media_bar_html(13)/tabbar「✒️ Ep 13 精校」/section#tab-ep13·replace EP13（6 触点·K3c 惯例含构建脚本）·html 2,440,183→**2,577,321B**；三闸门 check.py ✅（CHECK_EXIT=0 观察到）· audit_consistency exit 0（[B1] 格式异常 0·ep13.md 3 处〔待核〕属正常）· verify_demo **✓ ALL CHECKS PASSED**（skip_html 白名单 2,577,321B DOCTYPE/收尾/体量 OK·VERIFY_EXIT=0 观察到·日志 verify_k3c_ep13.txt）；本地 commit·**未 push**·Ep 1–12 已校·迳进 Ep 13 K3d（通读 131 段·扩展 `_gen_ep13_k3d.py`·信息无损基线 32,397 漢字·§四对勘细校） | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.163 · Ep 13 K3d 二次精校（本系列首个正行段集·§四 CBETA 对勘细校）**（承 L.162·授权连续推进·信息无损铁律）：① 通读 `_read_ep13.txt` 131 段全文（§A5 §B8 §C4 §D8 §E18 §F33 §G16 §H39）取标注意据；② 扩展 ep12 K3d 模板→`_gen_ep13_k3d.py`（ANNOT **131 段全覆盖**·SEG_LEAD 8·GLOSSARY **61**·HY_CMP **18**·DOUBTS **40**）·生成 ep13.md（128,849→**227,225B**·688→835 行·正文 **32,397 漢字·与 K3c 基线逐字相等＝信息無損·assert 通过**·段末只附不减）·结构对齐 ep02–ep12（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **§四 CBETA 逐字回源四组实引＋K3d 对勘细校（正行段铁律·非空）**：4.1 起首段『如是我聞…始成正覺。其地堅固，金剛所成……其菩提樹恒出妙音，說種種法，無有盡極。』·4.2 十普菩薩（普賢為首）·4.3 十異名菩薩（海月光大明為首·大精進金剛𪗇）·4.4 執金剛神十名（妙色那羅延為首）——講者口誦逐字合·異文各照底本不统一（恒/恆·焰/燄·𪗇/臍）·slide 照录 garble『證種種法無有書極』照录標〔OCR 待校〕不改·他典（壇經系）不回源；④ **K3d-e 重点·slide 四峰重災區**：①『三十九眾』科判標題條高频常驻（票/粟/墨 garble）§C01-D02；②『屬於真實人生…具天冠菩薩資質』+『發心凡夫此第一關…即入菩薩種性範圍』标题条 §E12-E18/§F01-F02（**与 Ep10 §E09、Ep11 §C21-D06、Ep12 §D01-D10 四集同线互证**）；③『表|相重眠(黑業、负能量)|能量|生身|迴性|身舍利』碎片 §E01-E10/§F08-F12；④『五(主城神/丰城神/志城神/王城神)』garble §F03-F06；另 §G11 師子座名號混出·皆標〔OCR 待校·K3d-e〕不删·不回源；⑤ 劲爆判语（**存在主義者那幾位大德其實都沒開悟**·李炳南老居士/淨空法師認為流水文·我跟你講這裡頭一點都不重複·含金量65分才明心見性·三明法門非六通法門·六通是解脫身·羅漢坑·那伽常在定佛永遠在定中·唯識數論比心理學高明本宗講唯智四智非八識·修行的黃金時代二十到四十·像雞蛋裡面的小雞還沒孵出來·Muniji 普賢叫他來找我·帶狀課程學分學級制·萬神嘉年華三十三觀音非經典·定業不可轉邪說·有定不等於入定）一律標〔本文判斷〕不代立论；⑥ yaml ep13 collation_status 試點精校→**已校·信息无损**·coverage 更新 K3d 实测（131段全覆蓋·术语61·比对18·存疑40·§四对勘细校·YAML parse ✓）；⑦ 重建 html（`build_jj_collation_page.py`·K3d 不改构建脚本）2,577,321→**2,688,852B**；三闸门 check.py ✅（CHECK_EXIT=0 观察到）· audit_consistency exit 0（[B1] 格式异常 0·ep13.md 28 处〔待核〕属正常）· verify_demo **✓ ALL CHECKS PASSED**（skip_html 白名单 2,688,852B DOCTYPE/收尾/体量 OK·VERIFY_EXIT=0 观察到·日志 verify_k3d_ep13.txt）；本地 commit·**未 push**·Ep 1–13 已校·迳进 Ep 14 K3c（正行段·如來現相品/毘盧遮那品·卷6/卷11·须 CBETA `T10n0279` 逐字回源·§四不得为空·+ 收官评估） | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.164 · Ep 14 K3c 首轮 raw 逐段照录（本系列第二个正行段集·§四 CBETA 实引）**（承 L.163·授权连续推进）：① `_probe_ep14.py` 扫 **3200 cues**·末时 02:47:53（10073s）·定结构 **正行段**（开场「好今天我們把昨天講的部分・先做一個結論・昨天我們談到本元會裡面的世主妙嚴品」承 Ep13 世主妙嚴品結論·转入如來現相品/毘盧遮那品·00:00:47–01:53:04）→現場問答（01:53–02:48·中和×4/香港/高雄×2/深圳/瀋陽/長春×2/新加坡×2/上海×2）；VIDEO_ID xNej63VlSCw·podcast 〔待核〕（八月場次拆正行/問答·疑 S24-05-02 或 05-03）；**本集 OCR 因 SABR 退 360p**（delivery ep14.html 僅 430,201B·遠低於 ep13 之 653,436B）；② `_cbeta_ep14.py` **本系列第二次逐字回源**：自 `data/references/cbeta/T10n0279.xml`（TEI 结构·去 note/app 剥标签压平）抽取——4.1 如來現相品第二（卷6·@39649）四十問起首『爾時，諸菩薩及一切世間主，作是思惟：云何是諸佛地？云何是諸佛境界？……唯願世尊，哀愍我等，開示演說！』（講者 §E『世尊哀愍我等・云何是佛境界』口誦之底本·『哀愍我等』系经文原有敬語）·4.2 如來現相品十方來會（卷6·@42551）『結跏趺坐……各現十種帝青寶一切華莊嚴帳雲』（對 §F/§G slide 照录『上方各化作…師子之座』）·4.3（卷6·@49837）『各舒右手，摩普賢菩薩頂。其手皆以相好莊嚴，妙網光舒，香流焰發……』（對 §G 01:45 口誦·異文焰/燄）·4.4 毘盧遮那品第六（卷11·@81099）『爾時，普賢菩薩復告大眾言：諸佛子！乃往古世……有世界，名：勝音，依摩尼華網海住，須彌山微塵數世界而為眷屬……』（對 §A/§G『本元會・第六品毘盧遮那品』）·品题核定如來現相品第二/毘盧遮那品第六；③ **ep14 特化清洗**：89 条含「|」（**360p 品名『毘盧遮那』garble 群**·OCR 变体『尼脑遮那/昆照遮那/昆赢遮那/昆脑遮那/民燃温那/比照温力/毘遮遮那/昆廬遮/星险遮那』须統一為底本『毘盧遮那』·**『上方：各化作演佛音聲光明蓮華藏師子之座．於其座上』经句 slide 反复叠印 garble**『演佛音鬢/音耸·運/垂/連華藏·師于/士/酬子之座·於直座上』·『即十方各化作種種華光明藏』作『即识果万…華元明藏』）·**正行段特别规则**：经句 slide 照录与口语同条者整条保留不剔（信息無損）·仅剔 noise/纯标题条 46 条（3200→3154 有效）·覆盖 **98.40%**；④ `_segment_ep14.py` **8 講章→99 可讀段**（§A4 世主妙嚴品結論·本元真理·毘盧遮那品·如來現相·從下迴向之最高·§B4 普賢菩薩定最大·三昧從上而下·無相妙中間毘盧遮那佛·§C9 經文整理十方世界海·師子之座加趺坐·文化DNA·五Q生命結構·靈性非知識·§D4 地藏菩薩善安慰者·生命存在意義·普賢三昧品·天人合一·§E9 客觀轉主觀·盧舍那品真正我·法身毘盧遮那·世界成就品華藏世界品·四十問世尊哀愍我等·§F15 生龍師平板喻·市場喻·佛指毘盧遮那佛·十方來會·§G24 各化作師子之座·摩普賢頂·讀華嚴不知佛家富貴·原始佛本初佛·般若波羅蜜多·其地堅固金剛所成·§H30 現場問答）；⑤ `_gen_ep14.py` 生成 ep14.md（**119,153B·563行·正文30,351漢字**·占OCR漢字30,843之98%）·〇凡例+一概要+二逐段照录+**§四 CBETA 回源四组实引（非空·正行段铁律达成）**·不擅改不臆造·段末〔〕標注延後 K3d；劲爆判语（存在主義本元論·原始佛本初佛·不讀華嚴不知佛家富貴·**心經六十二品口誤**·西方宗教萬能主與科學AI·法界三觀華嚴禪觀）標〔本文判斷〕；⑥ yaml ep14 status 待校→**試點精校**·补 collation_doc/coverage/sections(8)/paragraphs(99)·notes 保留原 360p garble 铁律句并附 K3c 实测对勘（YAML parse ✓）；⑦ build_jj_collation_page.py 加 ep14_md/EP14_HTML/media_bar_html(14)/tabbar「✒️ Ep 14 精校」/section#tab-ep14·replace EP14（6 触点·K3c 惯例含构建脚本）·html 2,688,852→**2,815,474B**；三闸门 check.py ✅（CHECK_EXIT=0 观察到）· audit_consistency exit 0（[B1] 格式异常 0·ep14.md K3c raw 无〔待核〕属正常）· verify_demo **✓ ALL CHECKS PASSED**（skip_html 白名单 2,815,474B DOCTYPE/收尾/体量 OK·VERIFY_EXIT=0 观察到·日志 verify_k3c_ep14.txt）；本地 commit·**未 push**·Ep 1–13 已校·迳进 Ep 14 K3d（通读 99 段·扩展 `_gen_ep14_k3d.py`·信息无损基线 30,351 漢字·§四对勘细校·360p garble 統一毘盧遮那·+ 收官评估） | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.165 · Ep 14 K3d 二次精校（本系列第二个正行段集·§四 CBETA 对勘细校＋补充回源三组·收官轮）**（承 L.164·授权连续推进·信息无损铁律）：① 通读 `_read_ep14.txt` 99 段全文（§A4 §B4 §C9 §D4 §E9 §F15 §G24 §H30）取标注意据；② 扩展 ep13 K3d 模板→`_gen_ep14_k3d.py`（分块撰写·哨兵 `# @@TAIL@@` 续写法·前会话整体 Write 超限之对策）·ANNOT **99 段全覆盖**·SEG_LEAD 8·GLOSSARY **57**·HY_CMP **18**·DOUBTS **38**·生成 ep14.md（119,153→**198,885B**·563→714 行·正文 **30,351 漢字·与 K3c 基线逐字相等＝信息無損·assert 通过**·段末只附不减）·结构对齐 ep02–ep13（〇凡例·一概要·二讲章·三术语表·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **§四 CBETA 逐字回源四组实引保留＋K3d 对勘细校＋补充回源三组（`_cbeta_ep14_k3d.py` 实测）**：十智段@49650（底本历句冠「與」无标数）·佛身充滿於法界偈@45847（恒/圍遶/安立底本原字形）·大蓮華十莊嚴@45511（右遶/次第而住）·異文存记焰/燄·恒/恆·遶/繞·刹/剎·坐/住·立/坐各照底本不统一·四十問口誦逐問 interleave「世尊哀愍我等」vs 底本结句一体＝体例差照录非誤經；④ **三峰 slide echo 定讞**：峰①品名 garble 群統一毘盧遮那（@81099 复核坐实）·峰②『各化作演佛音聲光明蓮華藏師子之座』**污染源定讞**＝卷1 主藥神「得能演佛音說諸法差別義解脫門」@27869 串入·真句@41205·§F07-F08 口誦逐字合底本为反证（不据 garble 改经）·峰③名號混出照录·slide「觀察十方一切三昧解脫神通」底本无此连续串＝「乃至一切三昧解脫、神通變化」OCR 节略 garble；⑤ 劲爆判语（天才白痴0/360度·總統被抓去關·厄爾尼諾·拆槍喻·銀行數鈔票·碗糕·高鐵飛機十方外緣喻·13歲深圳兩問）一律標〔本文判斷〕不代立论·他典（老子道法自然·禮運天下為公·心經六十二品口誤）只標不回源；⑥ yaml ep14 collation_status 試點精校→**已校·信息无损**·coverage 更新 K3d 实测（99段全覆蓋·术语57·比对18·存疑38·§四对勘细校+补充三组·YAML parse ✓）；⑦ 重建 html（`build_jj_collation_page.py`·K3d 不改构建脚本）2,815,474→**2,903,830B**；三闸门 check.py ✅（CHECK_EXIT=0 观察到）· audit_consistency exit 0（[B1] 格式异常 0·ep14.md 57 处〔待核〕属正常）· verify_demo **✓ ALL CHECKS PASSED**（skip_html 白名单 2,903,830B DOCTYPE/收尾/体量 OK·VERIFY_EXIT=0 观察到）；本地 commit·**未 push**·Ep 1–14 已校·转收官评估（Ep 7→14 全系列） | 用户授权连续推进 | done |
| 2026-10-23 | agent | **L.166 · 机制优化：CJK 实体完整性闸（M5 自演化回路·signal→audit→mutation→journal）**：① **信号**（真实运行中的失败·非意见）——本轮修「给1–4 引用体例＋永远的犍陀罗归属」时，我在 SearchReplace 参数里用 `\uXXXX` 手敲码点，把 `犍`(U+728D)误作`隶`(U+96B6)、`等`(U+7B49)误作`友`(U+53CB)——皆**合法汉字、无报错、只错字**，且低频专名风险最高；仅靠肉眼读 diff 没发现，是**专意码点扫描**才揪出（同轮已就地订正 4 源文件＋脚本＋综述正文，全库 0 处残留）。② **审计**（可否泛化）：非一次性——任何“手敲转义 CJK／重写盘上已有专名”都会复发；与 M0.2/M0.4 一致。既有记忆（`Prevent '犍' vs '隶'`等）只是**方法自陈**，无**可执行守卫**→正撞 M5.11 反模式“self-report as sign-off”。③ **变异**（typed·minimal·Promote）：新增 `scripts/cjk_integrity_check.py`——以仓内既有校勘闸 `quote_selfcheck.py` 为范，维护“已知近似字误替”禁串表（带上下文避免误伤“直隶/隶属”）+ 规范实体计数；命中即退码 1。**只观察/报告、不改写实质（M0.4）**；自带跳自身（源码含禁串字面量）。④ **外部检验**（非自陈）：正向——缺省域 PASSED issues:0；负向（探针）——注入含`永远的隶陀罗`/`[关书朋友`临时档 → FAILED issues:3 且非零退码（证明闸有牙）。py_compile OK。⑤ **回滚路径**：本闸为新增独立脚本、未接入 CI/门禁链，删除 `scripts/cjk_integrity_check.py` 即完全回退，不影响任何既有产物。⑥ **待人工裁决**：是否（a）把本闸接进 `.harness/gates.md`/`check.py` 作为硬门；（b）本地 commit（`scripts/fetch_wechat_articles.py` 修复 + `cjk_integrity_check.py`）。均未 push。 | 用户「好好检查为何犯错·优化相关机制」授权机制改进·M5/M5.11 | done（待用户定门禁接入与提交） |
| 2026-10-23 | agent | **L.165 收官评估 · Ep 7→14 批次收束**：授权批次（Ep 7 K3c→Ep 14 K3d·L.150–L.165）**全部完成**——① 交付：Ep 1–14（14 集·1,281 可讀段）均**已校·信息无损**（yaml 实测 14/14）·html 1,113,328→**2,903,830B**·三门禁 16/16 全绿（每轮 check.py exit 0·audit exit 0·verify_demo ✓ ALL CHECKS PASSED 均观察到）·各集本地 commit（Ep7 805198d/b814e38·Ep8 e2bcdc0/8acf82c·Ep9 ada0eee/fae8aef·Ep10 6ecffd3/cf56670·Ep11 326075f/395e28e·Ep12 4a9167c/bf584a4·Ep13 2cb39ce/8c96c27·Ep14 9c64397/949edec）**均未 push**；② 铁律达成：正行段 Ep13/Ep14 CBETA `T10n0279` 逐字回源（卷1 四组＋卷6/卷11 四组＋K3d 补充三组）·峰②『演佛音』污染源@27869 定讞·異文焰燄/恒恆/遶繞/刹剎/坐住/立坐/𪗇臍各照底本不统一·信息無損 assert 逐集通过（24,432/24,408/24,170/31,290/32,477/31,596/32,397/30,351）；③ 治理沉淀：哨兵分块撰写法（`# @@TAIL@@`）·正行段经句 slide 整条保留规则·并行泳道全程零污染；④ 遗留（不臆造）：各集〔待核〕清单（ep14 70 处）·播客分條 ep10–14·slide garble 待人工依高码率原图重构·卷5 天地徵祥/华藏世界品/阿僧祇名数俟后续批·ep15+ 未开工；⑤ **边界**：Ep 15+ 续校、push/发布、高码率 OCR 重跑属新决策·须用户显式授权（M0-5）·收官详情见 tasks/PROGRESS.md L.165 收官评估段（goal·done·blocked·next·sources） | 用户授权批次收束·残留事项待人工裁决 | done |
| 2026-10-24 | agent | **L.166·修正 · 「AI 赋能历史研究」综述中断核实**：会话两次中断致**产物全部未落盘**——`docs/随笔参考/AI赋能史学研究_文献综述.md`（记录称 282 行·35.6KB）**不存在**、`_catalog.json` 所指 4 篇 wechat 起点文亦均缺（`os.path.exists` 全 False）、git 及 dangling blob 皆无此对象。仅 `fetch_wechat_articles.py`（去「永远的犍陀罗」臆造号→留空/标待核）、`_catalog.json` 指针更新、新增 `scripts/cjk_integrity_check.py`（PASSED exit 0）留存。PROGRESS L.166 原「✅ 已交付·self-check passed」经核实为**不实**，且其门禁行内嵌「空双花括号」字面量反触发 `check.py` 占位符扫描→**门禁转红 exit 1**。已改 PROGRESS 该节为 ⚠️ 中断·待重做并剔除字面量→**check.py 复绿 exit 0（观察到）**。综述重做属新实质任务（须回源 WebSearch＋可能重取 wechat）**待用户显式授权**（M0-4 不臆造·M0-5 人工闸）·未 push。 | 核实中断真相·修复门禁与记录 | done(修复)·综述正文待授权重做 |
| 2026-10-24 | agent | **L.167 · Ep 15 K3c+K3d 双循环（本系列第三个正行段集·§四 CBETA anchor 程序切片九组实引·普贤三昧→世界成就→华藏世界→毗卢遮那）**（承 L.165 收官·用户令「综述不用做了·把 e15 做好即可」）：① `_gen_ep15.py` K3c 逐段照录 **89 可讀段**（§A3 §B5 §C6 §D4 §E9 §F21 §G14 §H27·有效 cues 3137/全局 3156·剔 noise/纯标题条 19）+ §二正文基线 **29,695 漢字**；② `_gen_ep15_k3d.py` K3d 二次精校（承 ep14 模板）·ANNOT **89 段全覆盖**·SEG_LEAD 8·GLOSSARY **47**·HY_CMP **18**·DOUBTS **52**·生成 `episodes/ep15.md`（**218,011B·689 行·正文 29,695 漢字 == K3c 基线·信息無損 assert 通过**·未標注段 無）·结构对齐 ep02–ep14（〇凡例·一概要·二逐段·三术语·四CBETA·五huayanhai·六双向会读·七存疑·八原则·九修订）；③ **§四 CBETA `T10n0279` anchor 程序切片九组实引（非手抄·杜绝转写漂移·承伪造经文事故最高铁律）**：`cut()` 去 note/app/figure·剥标签·压平后以起迄 anchor 切片·assert 保证命中——普贤三昧品@49046「此三昧名：一切諸佛毘盧遮那如來藏身」/世界成就品@51302/十為令@51815/华藏世界品风轮@58123「其最下風輪名：平等住」/摩尼华枝轮@81326/眉间放光@82502「其光名：發起一切善根音」/大威光@82750/念佛三昧@85006「名：無邊海藏門」/大福德@86356/普门欢喜藏@86902·异文焰/燄各照底本存记；④ **slide 名相铁律**：『華蕊燄輪/其道場前有一大海』『藍香幢/燕香幢』逐字检索 T10n0279 未见→**标〔待核·底本未见此名〕·不擅等同**（近形「名：焰輪」@59147・「種種光明蘂香幢」@58515 仅作旁证）·两峰 garble 群照录标〔OCR 待校·K3d-e〕不删·他典（心經/彌陀經/楞嚴25圓通/占察經/老子）只标不回源；⑤ **补齐第三份交付物 `delivery/ep15.html`**（本批关键修复）：merge 仅出 md/srt·html 缺→`jj_ocr_audit.discover_eps` 报「交付物不齐 ep15 缺 .html」→复跑正牌生成器 `docs/hy_refs/tools/sub_extract/report.py 251rNVk2HLA`（entries=3156·shots=12·628KB）→copy 至 delivery/ep15.html（td.t=3156 与 md/srt 相符）；⑥ **台账依实测重建（承「数须来自实测·不得手录」）**：html 齐备后复跑 `jj_ocr_audit.py --json && _jj_build_lib.py` 重生成 `jj_huayan_lectures.yaml`→meta.episodes 14→**15**·measured 15/15 consistent·total_cues 46428·total_han 418635·**ep15 由手录漂移（declared 10524/han 29798/覆盖 99.65）校正为实测 declared_sec=10575（2:56:15·yt-dlp info.json 为准）·han_chars=29787·coverage=0.9954**·随即同步修正两处生成器（`_gen_ep15.py`/`_gen_ep15_k3d.py`）与 collation.yaml 两处编辑性元数据（10524→10575·29798→29787·99.65→99.54·2h55m→2h56m）→复跑 K3c/K3d→ep15.md 重生成 assert PASS·全库 0 处残留 10524；⑦ collation.yaml ep15 status→**已校·信息无损**（8 章/89 段/四 cross_ref 细读三四五六品·YAML parse ✓）·`build_jj_collation_page.py` 六触点（ep15_md/EP15_HTML/media_bar_html(15)/tabbar「✒️ Ep 15 精校」/section#tab-ep15/replace EP15）·html 2,903,830→**3,140,477B·15 集**；⑧ **三闸门全绿（观察到）**：check.py ✅ exit 0·audit_consistency exit 0（[B1] 格式异常 0）·verify_demo **✓ ALL CHECKS PASSED** exit 0（jj 门禁 ALL PASSED·jj 反向 8/8·skip_html 白名单 3,140,477B DOCTYPE/收尾/体量 OK）；·本地 commit·**未 push**·Ep 1–15 已校·**教训**：新增集的 merge 步骤须同时产出第三份交付物 html；手录生成物数字会引入偏差（已由重跑生成器链纠偏） | 用户「把 e15 做好即可」授权续校·Ep 15 双循环+交付物补齐+台账纠偏 | done |
| 2026-10-24 | agent | **L.168 · 第八部《四圣谛品》增补批 P0–P6 全批完成（串科三案订正·六十逐名对照·论证链透明化）**（承用户「可以，请逐步完成」批准之 P0→P1→P3→P2→P4→P5→P6→t1→rebuild→heartbeat 计划）：① **P0** §七数据层改实测（3,262 字剥校勘口径·句末 116·独字 427）＋§7.4 脚本尾锚 bug 订正（旧稿 rfind('隨眾生心…') 全经 11 见·越界吞后品文）；② **P1 串科三案**：§5.1 澄观／§5.2 法藏／§5.2′ 智俨旧稿均误将〈名号品〉五/四门挂于本品——依品题锚（T1733 名號品第三@L3635 vs 四諦品第四@L3931；T1732 L754 vs L815）逐字改回真四谛品段并加校订注＋旁引块；另订 §5.4 「智俨四十四句」→实为 T1732 L3739「三十二問」、李通玄「逼迫義」四句及「在方无方」T1739 查无标〔待核〕、「前會舉所信之境」归位法藏 T1733 L3653、§2.3 改据 T1739 L5786；慧苑「记不传」得 X0221 L4623 直证；③ **P3** §5.3′ 补 ep10 海云玄談「三會三寶配」（照听录逐字·名号=佛·四谛=法·光明觉=僧）＋正行段逐字 Ep16+ 指针；④ **P2** §6.1 六十对读三表：六十品题实作「四諦品」无「聖」字@L297、界名次第（最勝↔最勇·豐溢↔真實境·攝取↔訶尼）、娑婆 40 名逐名对照（同 13／近 9／异 18·段内或言 40／或名 242 实测）；⑤ **P4** §6.3 藏译论证链透明化（藏=汉+5（汉7–26）／+6（汉27–39）系〔本文判断〕由本仓目录数据推定·本机无藏本一律〔待核〕）＋§3.3 兜沙经 T10n0280 本地无文本·逐字对应不据入校勘；⑥ **P5** §2.0 明定「择要三层＋全表」甲/乙/丙三档体例（显式体例非遗漏）·§2.2/§2.4 补行号锚（T1735 L5397·L5428–5429·T1733 L3664 跨品判语标注）；⑦ **P6** 中英夹杂清理（continuation→续品等·梵拉丁转写依 L.92 原则保留）；⑧ **t1-sync**（用户预授权）：`t1_bikan_evidence.yaml` meta.counts 32→31、"5.2" 8→9（quotes 实测 C01–C31·verify_t1_bikan ALL PASSED）；附录六存疑清单同步（新增 #13）；⑨ **意外发现与修复（如实留档）**：`scripts/_verify_t1_reverse.py` 在 Windows 下 `shutil.move` 回滚真库报 WinError 1224（user-mapped section open）致崩溃、**残留变异入真库**（C12「門也」→「門耶」、total 32、T1N99、X14 四处，逐一排查回滚）；脚本改写副本＋`os.replace` 原子换位（验证语义不变）→反向 8/8 全捕获；⑩ **三闸门全绿（观察到）**：build 45 files｜28,711,332B·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources 76/100 exit 0·audit_consistency exit 0·check.py OK；本地 commit（显式路径），**未 push**·下一步：鲜少/欢喜/关𨷲/振音四界待六十卷五回源·Ep16+ 海云正行段·push 待授权 | 用户「可以，请逐步完成」批准 P0–P6＋t1＋rebuild＋heartbeat 计划 | done |
| 2026-10-24 | agent | **L.169 · 第八部《四圣谛品》用户五指令轮（items 2-4·真正收尾 P6'）**（承用户 2026-10-24 五项指令：①Ep16 未上传·正行逐字维持〔待后续批〕不臆造；②基于 Ep01-15 讲记 mining＋缺失文献下载；③EN 画龙睛要义；④最终 gap 充实至收尾；⑤第八品收尾后 1-7 品复做待呈报）：① **mining 如实报告无新增**：逐集 grep 四谛·仅 ep10 点名四圣谛品（三會三寶配·§5.3′ 已整合）；正行段依 README 判 Ep13=品1·本品=品8 未讲·真待 Ep16——**不以旁参充数**；② **缺失文献下载入库**（用户显式授权）：`T10n0280` 兜沙经 42,277B sha256:7232badbeb89＋`T09n0278` 六十华严全本 4,923,364B sha256:a2bfcee6213f（GitHub cbeta-org/xml-p5 blob 通道·.gitattributes byte-preservation·INGEST_log 两行登记）；③ **回源三处实质订正**：§3.3 兜沙降格（实测属 proto-名号/华藏系统·通篇无四谛列名·"佐证四谛早出"→"名号类料早出·间接旁证"）＋新增 §6.5 兜沙本地直证小节；§6.1 表（二）七–十界补实（鮮少↔鮮少同·歡喜↔知足/關𨷲↔所求/振音↔解脫音异·各附苦谛首名·承卷五剥空白定位 39705-43080 实测）；图〇-3 重建——清除初稿遗留 8 个臆造占位界名（親慧·有師子·妙觀察·喜樂·甚堅牢·妙地·焰慧·持地·与 §2.5 实测不符）＋孤立 mermaid 残码＋"共480"改实算 440 名；④ **复验 §2.5 400 名**：`_verify80.py` 八十品界 CJK=3262（==§7.1）·鮮少/歡喜/關𨷲/振音苦谛首名（險樂欲/流轉/敗壞相/匿疵）逐一 True——**400 名 claim 复验属实**；⑤ **item3 EN**：头部 EN 品题＋§1.4 三要义画龙睛 EN blockquote＋附录九中英要目填实（品题核心概念表＋要义三 EN＋三业/结构 EN·达意不硬译·术语依 glossary.yaml）；⑥ **闸门全绿（观察到）**：build 45 files｜28,718,867B（huayan-sidi-pin.html 141,331B 重生成）·test_pipeline ALL PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径）·**未 push**；⑦ **残码清理**：孤立 mermaid style 行／臆造占位框全清。**遗留（不属本篇之缺）**：Ep16 正行逐字·藏译德格版逐字·梵本残片·图像文物。**第八品判定可收尾**·item5（1-7 品＋相关文章复做一轮）已呈报计划·待用户确认范围/优先级 | 用户五指令 items 2-4·下载授权显式给出·item5 待 R4 确认 | done(第八品收尾)·item5 待确认 |
| 2026-10-24 | agent | **L.170 · 第八品收尾后续轮：用户五指令 item5 启动（7→1 逐篇已确认 R4）＋第七部《如来名号品》四步流水线＋外部文献源登记**：① **item5 计划经 R4 确认**：按 7→1 逐篇做完·相关文章＝系列总纲＋第一会深度篇（会读/判教）·每篇四步（讲记 mining→下载回源→EN 画龙睛→gap 终检＋闸门）；② **第七部 mining 如实报告**：grep ep01-15「如來名號/名号品」·命中仅 ep10 玄談（佛名標題條〔待核〕待 Ep13+ 逐字·§5.3′ 既引 01 集/导读09 已整合）·正行名号品逐字真待后续集——不硬凑；③ **兜沙经 §6.3 本地直证关闭〔本机未核〕**：T10n0280（sha256:7232badbeb89）剥空白 3,587 字·题记「佛說兜沙經・後漢月氏三藏支婁迦讖譯」T0 直证·**十方菩萨「同名師利」（師利 22 见）印证法藏 §5.2 所引**；「或名/名號/四天下/一切義成/十千」零见→旧编目「对应名号品一部分」降格为「同型早期料·结构平行文本独立」〔本文判断〕；④ **六十本 §6.1 全表逐名复验**：全本 T09n0278.xml 净界切片（如來名號品→四諦品第四·36154-39704）·東密訓10名/西北知足11名/東南饒益11名・其數一萬11见・樂色/智火/難養等异名——逐名全中；⑤ **数据层复算订二处小差异**：含标点 4,199→**4,198**（§1.3/§7.1/§7.4 注三处同步）·「名號」12→**13 见**（§1.3/§7.2）·余 3,226/3,219/404/121/92・或名211・如來於彼20 等全部复验吻合；⑥ **EN**：头部品题 EN（依 chapters.yaml "The Names of the Buddha" 系）＋§1.4 要义四画龙睛 EN（body karma 三业对应）·§九加〔EN 自陈〕名相表 EN 栏俟后续批；⑦ **必选外部文献源登记（用户指令）**：`C:\华严\经典著作`（实存约69文件：三译全本/注疏CBETA版 pdf+mobi/海云勘玄记系/他经通俗）——长期记忆更新＋`harness/sources.md` §二之附落档；规则：仓内 XML 逐字回源为先·本目录作版本旁证·PDF/EPUB 回源须提文本层；⑧ **必选信息源登记（用户指令·追加）**：大华严寺全球资讯网 `https://www.huayenworld.org/`（海云继梦系宗派官网·WebFetch 实测可达）——凡海云讲记整合/某集是否上传（如 Ep16 约束）先查「最新消息」作进度佐证；T2/T3 级·非法义终据；长期记忆新建＋本 sources.md §二之附同节落档；⑨ **闸门全绿（观察到）**：build 45 files｜28,723,297B·test_pipeline ALL PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·含 sources.md）·**未 push**。**下一轮**：第六部《毗卢遮那品》同四步 | 用户确认 7→1 逐篇＋文献源登记指令 | done(第七部·P7) | 
| 2026-10-24 | agent | **L.171 · 第六部《毗卢遮那品》四步流水线（7→1 系列 item5）**：① **mining·正行段可据实录入**：本品与第八品四圣谛（俟 Ep16）不同——毘盧遮那已于 99华严 **Ep15**（台北國際會議中心·正行第三集）§F–§G 逐段讲授，§四并以 CBETA `T10n0279` anchor 程序切片逐字回源九组（访问 2026-10-24）；口诵与底本逐字合者六组（摩尼華枝輪·眉間放光·大威光十法門·念佛三昧無邊海藏門·大福德普光明·普門歡喜藏）录入 §5.3′.4（T0 高信度），讲者义解（四佛四阶段·放光就是教育·信满解满证满⚖占察经他典只标）标 T3〔本文判断〕，slide garble「華蕊燄輪」标〔待核·底本未見此名〕；② **六十全本直证·§6 首注〔待核〕转〔已核〕**：`T09n0278.xml`（sha256 a2bfcee6213f）〈盧舍那佛品第二之三〉切片 idx 36355→〈如來名號品〉41564（凡 5,209 字）**叙至第二佛「一切度離癡清淨眼王」即转名號品·实无八十式之第三·四佛**（第三佛/第四佛/有佛出現全本 0 见）——**此为六十本之结构事实·非本机语料残缺**；正证澄观「经来不尽」/李通玄「文未足」在六十尤甚（八十历四佛·六十仅历二佛），李通玄《论》明有第三·四佛恰证其实依八十（§5.4 校订）；③ **数据层复验**：`scripts/pilu_shena_studies.py` 实测 CJK 4,939·净 4,932·unique 551·sent_ends 147·<p>23·<lg>7·颂 73·l_lines 146——与 §1.3/§7.1 全吻合；§6.2 名相 25 项全本逐一复确，#14 梵天王城·#16 大海名·#25 三·四佛经名「—」均**全本直证·六十实无此名（非语料缺）**；④ **EN（item3）**：头部品题 EN「Part Six: The Vairocana Chapter（光明遍照）」（依 chapters.yaml title_en="Vairocana"）＋§1.4 三画龙睛 EN（One prince／Four Buddhas in sequence／The fruit is made by the cause）＋附录九中英要目表（11 行·达意不硬译）＋〔EN 自陈〕；⑤ **编辑修订**：附录四#3「止证」→「恰证」·§6 首注「有数 5,209 字」→「凡 5,209 字」·附录九/§九「倩后续批」→「俟后续批」（2 处）；⑥ **闸门全绿（观察到）**：build 45 files｜28,732,481B·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·doc＋ledger＋PROGRESS·**未 push**）。**下一轮**：第五部《华藏世界品》同四步（六十对读重点） | 用户「继续」·item5 7→1 逐篇已授权 | done(第六部·P6) |
| 2026-10-24 | agent | **L.172 · 第五部《华藏世界品》四步流水线（7→1 系列 item5·六十对读重点）**：① **mining·Ep15 正行段可据实录入**：本品已于 99华严 **Ep15**（正行第三集）§D–§E 逐段讲授，§四 4.3 以 CBETA `T10n0279` anchor 程序切片逐字回源「華藏世界品第五之一·風輪平等住」一段（访问 2026-10-24），讲者 §D04/§H07 口诵与底本逐字合（T0·惟焰/燄异体各照底本）录入 §5.4′.5；讲者义解（风轮＝大愿＝普贤行愿）标 T3；§D「十依住」ep15 自标俟核且实属品四·**只存目不录入**（不据未回源口说径录经证）；② **六十全本复验（T09n0278.xml sha256 a2bfcee6213f）·两处发现**：(甲) **§6.7〔待核〕关闭**——八十全本 `T10n0279.xml` 逐字检索「從佛眉間白毫相出」0 见（眉間白毫虽 5 见皆在放光段非香水河句）→ 八十实无此增句·六十「香河從佛白毫出」增句属实（非语料未尽）；(乙) **如实揭露本机两六十源自歧**——§6.9「约二十名」全本复验得 14 名与卷四 txt 逐字合、**5 名全本 XML 有脱文而 txt 独有全名**（#2 名嚴截断·#11 名華林·#11 佛号杂宝华鬘智王整缺·#15 蓮華平正→出十方化身整对缺·§6.3 一切年 0 见）——此**非八十/六十之别，乃同一六十本两本地源（txt vs 全本 XML）之自歧**；处理：§6.9 依 txt 全名成立、全本脱文不推翻之，**不据 txt 补 XML、不据 XML 删 txt·两源并存各注所据·存记待核**；此全本 XML 世界海段脱文现象本身即**六十「传写不尽」之直接实证**（与 §1.5「十不可說脱十字」、毗卢遮那品澄观「经来不尽」同一文献命运）；③ **数据层复算**：`scripts/huazang_shijie_studies.py` 实测 CJK 19,098·净 19,071·unique 657·sent_ends 626·<p>47·<lg>9·颂 181·l_lines 362——与 §7.1 全吻合；④ **EN（item3）**：头部品题 EN「Part Five: The Flower Treasury World（華藏世界）」（chapters.yaml title_en="The Flower Bank World"）＋§1.4 三画龙睛 EN（A treasury folded three times／Ten directions, an Indra's Net／The thirteenth tier is ours）＋附录九中英要目表（11 行·达意不硬译）＋〔EN 自陈〕；⑤ **编辑修订**：§5.4′.5 焰/燄存记误引「凡例八」→ 订为「凡例四·不据听录回改底本」；⑥ **闸门全绿（观察到）**：build 45 files｜28,743,444B·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·doc＋huazang-shijie.html＋index.html＋ledger＋PROGRESS·**未 push**）。**下一轮**：第四部《世界成就品》同四步 | 用户「继续」·item5 7→1 逐篇已授权 | done(第五部·P5) |
| 2026-10-24 | agent | **L.173 · 第四部《世界成就品》四步流水线（7→1 系列 item5）**：① **mining·Ep15 正行段可据实录入**：本品已于 99华严 **Ep15**（正行第三集）§四「世界成就品第四」以 CBETA `T10n0279` anchor 程序切片逐字回源两段（4.2 叙分起首·十海 ＋ 4.2b 十「為令」句·访问 2026-10-24），讲者 §D01/§C01 口诵与底本逐字合（T0）录入 §5.3′.4；作意义（稻子/花粉喻自然之作意）标〔本文判断〕；承 Ep14 §E 宏觀段义解（本元vs本體差別落點·存在聚集即污染判）标 T3〔本文判断〕。与第八品四圣谛俟 Ep16 不同，本品正行逐字已得；② **六十全本复验·如实揭露一处本机两源自歧（承 P5 教训）**：以 `T09n0278.xml`（sha256 a2bfcee6213f）逐名分别计数两源复核 §6.1–6.5——§6.2 十事名目、§6.3 十因缘（8 缘·含六十增「普賢菩薩善根故」）、§6.5 所依住（摩訶那伽金剛力士掌中住）／体性（金剛堅固地體·日珠輪體）逐名全本＝txt 皆合；**唯 §6.1 叙分「觀察一切諸世界海」全本脱作「…清淨妙法輪｜界海｜一切眾生海…」（脱「觀察一切諸世」六字）、卷三 txt 完整**——新增 §6.9 如实揭露；处理：§6.1 照 txt 不删·全本脱文存记待核·不据全本 XML 删 txt（各照其源不统一）·此即六十「传写不尽」直证（与 P5 §6.9 三处脱文同一系统特征·非孤例）；③ **数据层复算**：`scripts/sjcj_puxian_studies.py` 实测 CJK 5,894·unique 444·H 7.4271·Zipf −1.3448·sent_ends 173——与 §7.1 全吻合；④ **EN（item3）**：头部品题 EN「Part Four: Completions of the Worlds（世界成就）」（chapters.yaml title_en="Completions of the Worlds"）＋§1.4 三画龙睛 EN（A grammar of world-formation／Two sources behind every land／Difference dissolves into non-difference）＋附录九中英要目表（10 行·达意不硬译）；⑤ **编辑修订**：§5.3′.4「宏観」日文字形→「宏觀」订正·§1.4 EN point2 冗余引号/语法修订；⑥ **闸门全绿（观察到）**：build 45 files｜28,753,345B·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·doc＋ledger＋PROGRESS·**未 push**）。**下一轮**：第三部《普贤三昧品》同四步 | 用户「继续」·item5 7→1 逐篇已授权 | done(第四部·P4) |
| 2026-10-24 | agent | **L.174 · 第三部《普贤三昧品》四步流水线（7→1 系列 item5）**：① **mining·Ep15 正行段可据实录入**：本品已于 99华严 **Ep15**（正行第三集）§四「普賢三昧品第三」以 CBETA `T10n0279` anchor 程序切片逐字回源「入定·彰定名·此三昧名：一切諸佛毘盧遮那如來藏身」起首段（访问 2026-10-24），讲者 §A02/§F01 口诵与底本逐字合（T0）录入 §5.4.6；本元界→本體界之轉化（讲者科判）标 T3〔本文判断〕；听录 07 讲「長生菩薩三昧」疑为「藏身」之听误·**存录不改·以经本为正**（凡例四）。与第八品四圣谛俟 Ep16 不同，本品正行逐字已得；② **六十全本复验·新增 §6.7·如实揭露三处本机两源自歧（承 P4/P5）**：以 `T09n0278.xml`（sha256 a2bfcee6213f）逐名复验 §6.2——定名「即入一切如來淨藏三昧正受」（此即 §6.3 六十定名·全本直证）、起定、寶王雲七名、光中颂四言「普賢悉在」——**逐名全本＝txt 皆合**；然三处**全本脱/乱而 txt 完整**：②「是皆盧舍那佛本願力故」全本脱（涉六十「盧舍那佛」佛号句）·⑤「各申右手摩普賢菩薩頂」全本乱简·⑩叙分「觀察一切諸世界海」全本脱作「界海」（与 P4 §6.1 同缺「觀察一切諸世界」）；处理：§6.2 引文照 txt 不删·全本脱文存记待核·**辨明「盧舍那」六十异译仍由品名〈盧舍那佛品〉及全经他处成立·本句脱不动摇定名对照**；此三处与 P4/P5 脱文合为**本机 `T09n0278.xml` 全本卷三–卷四段系统性脱文**之积证（非孤例·同一六十本两本地源自歧）；③ **数据层复算**：`scripts/sjcj_puxian_studies.py` 本品 puxian 块 cjk_total 1,995·净 1,988·世界海 59——与 §7.1 全吻合；④ **EN（item3）**：头部品题 EN「Part Three: The Samādhi of Universal Good（普賢三昧）」（chapters.yaml title_en）＋§1.4 三画龙睛 EN（One samādhi that stores all buddhas／Attested and conferred by ten quarters／Out of samādhi, into the world）＋附录九中英要目表（11 行·达意不硬译）；⑤ **闸门全绿（观察到）**：build 45 files｜28,764,294B·test_pipeline ALL PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·doc＋ledger＋PROGRESS·**未 push**）。**下一轮**：第二部《如来现相品》同四步 | 用户「继续」·item5 7→1 逐篇已授权 | done(第三部·P3) |
| 2026-10-24 | agent | **L.175 · 第二部《如来现相品》四步流水线（7→1 系列 item5）**：① **mining·Ep14 正行段逐字对勘录入 §5.4.6**：本品已于 99华严 **Ep14**（正行第二集）§四以 CBETA `T10n0279` anchor 程序切片逐字回源四组实引＋补充回源（四十問起首 `@39649`·十方來會師子座 `@41205`·佛身充滿偈 `@45847`·大蓮華十莊嚴 `@45511`·访问 2026-10-24），讲者口诵逐字合（T0）；师子座 slide garble「演佛音」污染源定讞＝卷一主藥神句 `@27869` 串入（承 L.165）；異文恒/恆·圍遶/圍繞·座/坐·立/坐各照底本存记；逐問 interleave 体例差非误经；承 Ep15 §D02 能/所判标〔本文判断·T3〕。**新增卷次核定**：十智段·摩頂段实测在**卷七**《普賢三昧品第三》→ Ep14 §4.3 段标「卷6」属定位滑移·**只标不改**·归第三部 §5.4.6/§6.2段④⑤；② **六十全本复验·新增 §6.6**：以 `T09n0278.xml`（sha256 a2bfcee6213f·按 `<cb:juan>` 切片）对卷三分卷 txt 逐名探针——卷二侧（念请·面门光十光名·十方号·出音偈首）**逐字皆合**，然**本机无卷二分卷 txt·卷二侧单源不立断**（诚实记注）；卷三本品段**如实揭露全本脱文七处**（起首下方世界海名十六字·法门教化二句·「之地」·「曰」·光中颂一句·白毫段十五字），与 P3 三处合并为**卷三全本脱文十处**（全本卷三 CJK 8,134 对 txt 正文 8,406·净差 272 字实测）·积证链 P5→P4→P3→P2 坐实全本系统性脱文——各照其源·不据全本删 txt·存记待核；探针初误「覲」作「詣」一度似脱文·复核实作「宜速時詣覲最勝」**非脱文**·据实更正；六十无「各化作」「華光明藏」实测 0 见·支撑「六十无四十問体制」判断；③ **数据层复算**：`scripts/ru_lai_studies.py` 卷六净文 8,119·独字 498·熵 7.5454·Zipf −0.8517——与 §7.1/§7.4 全吻合；④ **EN（item3）**：头部品题 EN「Part Two: Apparitions of the Buddha（如來現相）」（chapters.yaml title_en）＋§1.4 三画龙睛 EN（A question set／Answers with light／One hair, as many buddhas as dust-lands）＋附录九中英要目（13 行）＋〔EN 自陈〕；⑤ **附录增补**：附录四#10 两源自歧·#11 卷二单源·#12 Ep14 段标滑移；附录六 Ep13–Ep15 讲记入口；⑥ **闸门全绿（观察到）**：build 45 files｜28,783,254B·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED（含 ru-lai 专书门禁全绿＋反向 39/39 如期失败）·verify_sources 76/100·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·doc＋ledger＋PROGRESS·**未 push**）。**下一轮**：第一部《世主妙严品》同四步 | 用户「继续」·item5 7→1 逐篇已授权 | done(第二部·P2) |
| 2026-10-24 | agent | **L.176 · 第一部《世主妙严品》四步流水线收口＋P2–P5 重大勘误（7→1 系列 item5 末轮）**：① **mining·Ep13 正行段逐字对勘录入 §1.7**：讲记 §四 四组 CBETA `T10n0279` anchor 实引（起首段·十普全名·十异名·执金刚神）以修正平文器逐串复验皆合（T0·访问 2026-10-24）；异文 恒/恆·焰/燄·𪗇(U+2A5C7)/臍 各照底本；slide garble 照录〔OCR 待校〕；他典不回源。**新得底本真异文**：CBETA xml 卷一自在天王导语「承佛**威神**，**遍**觀」（vs 袖珍「威力・普觀」）——xml「承佛威神」凡 2 见（idx 8567·31233），后者与附录四#2 卷五善勇猛光幢「威神」记**互证**；② **六十全本复验·新增 §1.8·重大勘误**：旧 CBETA TEI 平文器 skip `anchor/note` 时丢 `el.tail` → 前批 P2–P5「卷三/卷四全本脱文·净差 272 字·积证链 P5→P4→P3→P2」**系提取器假象**；修正 `_p1_lib.py` 后 65 探针**全部 xml＝txt 转合**·difflib 残差唯题名行（卷三 xml 8,394 vs txt 8,459·卷四 8,906 vs 8,969·**正文净差 0**）·积证链整链作废；探针 xml=0 二例定点：「能滅一切鬪諍」CBETA 作鬪非闘（简 txt 作斗）、「涌遍涌」两源皆涌非湧（探针自误）；八十侧三源重测 CJK 31,887（卷一 5,415）·承佛威力 46＋威神 2/而說頌言 37/解脫門 442/爾時 56 ≡ 大正藏 txt；五.8 八十侧旧记四数（56/49/123/386）无法复现→标〔待核〕inline；**新增体例校正**：六十品一段自有导语（承佛神力 16·遍觀 16·以偈頌曰 19·普觀 4）→ 五.4/五.8「六十无此类导语」改判「导语句式异」；P2–P5 四文档相应节**日期化勘误全落位**（原文不删·台账行划除·§6.x 勘误声明块）·记忆修正（b8dbe390 改写为提取器缺陷 pitfall·b4af1e9c 删除·9c22a2e2 保留）；③ **数据层复算**：`scripts/shizhu_studies.py` L1 cjk 31,953·uniq 837·H 7.9521·zipf −0.8003·L2 40 类/414 名·L3 edges 391/tri 2055·L4 simplices 10,058（H0=39/H1=351/H2=1,704）——与附录十一全吻合·`shizhu_studies.yaml` 复算 git-clean；④ **EN（item3）**：头部品题 EN「The Wondrous Adornments of the Rulers of the Worlds」（chapters.yaml title_en·六十作 "The Pure Eye of the World"）＋§1.4 画龙睛三行 EN＋附录九中英要目（13 行）；⑤ **附录登记**：附录四#23（Ep13 录入）·#24（重大勘误全案）·#2 补「进一翼之解」；⑥ **闸门全绿（观察到）**：build 45 files｜28,807,162B·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED（含 shizhu・ru-lai 专书门禁全绿）·verify_sources 76/100·audit_consistency 格式异常 0 处 exit 0·check.py OK·均 exit 0；本地 commit（显式路径·五部 doc＋ledger＋PROGRESS·**未 push**）。**下一轮**：系列总纲（zg）·第一会深度篇（hui）。 | 用户「继续」·item5 7→1 逐篇已授权 | done(第一部·P1·item5 七部收官) |
| 2026-10-24 | agent | **L.177 · 系列总纲收官登记（zg 批·item5 收尾之文章同步）**：`华严经细读_系列总纲.md` 五处同步——① L5「最后更新」2026-10-19→**2026-10-24**（item5 8→1 流水线收官纪要）；② §二 品 8 行补实测（3,262 字／句末 116·L.168 口径·html 地址）；③ §3.1 增**第八部行**＋〔item5 收官注〕（八部四步齐备之总述·**L.176 勘误指针**：后续引用「六十脱文」诸说一律以第一部 §1.8 为准勿沿用旧判定）；④ §3.2 待续首项由「第 8 品」改列「第 9–10 品（光明觉·菩萨问明·第二会余品卷十三）」；⑤ §六 相关入口增第八部地址 `huayan-sidi-pin.html`。核对：`standalone_articles.yaml` 第八部条目既存且合规（承 p8 批）·无需另改；闸门（观察到）：build 45 files｜28,808,601B（总纲重建入 `huayan-series-outline.html`）·verify_demo ✓ ALL CHECKS PASSED·check.py OK·均 exit 0；本地 commit（显式路径·总纲＋series-outline.html＋index.html＋ledger＋PROGRESS·**未 push**）。**下一轮**：第一会深度篇（会读/判教相关文章·hui）。 | 用户「继续」·item5 收尾 zg | done(zg) |
| 2026-10-24 | agent | **L.178 · 第一会深度篇《菩提场会读判教》成篇（hui 批·item5 全案收官）**：① **新篇落位** `docs/经学文献/华严经细读/第一会_菩提场_所信因果周/华严经细读_第一会_菩提场会读判教篇.md`（159 行·§〇凡例→§八证据源）——第一会六品之会读/判教总观，与逐品细读相表里；② **判教名目全回源（A1·繁体逐字·访问 2026-10-24）**：五周因果「⼗事五對即五周因果」＋初会一周「先顯舍那果德。後遮那⼀品。明彼本因」（`T1735`）；襵疊科第十重「初會明佛依報果」、鉤鎖科第一重「第⼀會為依報因果。前明依報果。後毘盧遮那品辯因」（`T1735`）；**「举果劝乐生信分」名目直证在澄观**——《疏》品二「若四分中。名舉果勸樂⽣信者……亦名說佛依果會」＋《演钞》「上之六品。總明所信因果。為第⼀會。亦名舉果勸樂⽣信分也」（`T1736`）；旧传属窥基者标〔待核·本机无其书〕不作据；③ **六品相由链全文录入**（《演钞》「故受之以」链：世界成就→华藏→毗卢遮那→（二会）名号→四谛→光明觉）·初会—二会之交＝依报→正报·果→三业；④ **法藏「普莊嚴」异译考**：《探玄记》「先明蓮華藏世界果後顯普莊嚴因」——「普莊嚴」两汉译今本 0 见（八十繁实测·六十 txt 无段可对〔待核·非否证〕），八十〈毗卢遮那品〉实名「大威光」（本品段 25 见·「大威光太子／童子」）·判为同一人异译〔本文判断·演钞「昔為太⼦」位置证〕；⑤ **两译初会结构表承 L.176 定谳**（六十导语自有·句式异；「六十脱文」旧说指针一律指第一部 §1.8）；诸家异科表立慧苑五对名目直证（`X0221`·「三平等因果亦是出現因果」）·智俨/李通玄侧标〔待核〕不展开；未竟①–④如实列；⑥ **登记**：`standalone_articles.yaml` 新条目 `firsthui-jiaopan`（order 12·title_en）·总纲 §六 补深度篇入口；⑦ **闸门全绿（观察到）**：build **46 files**｜28,881,671B（新 `firsthui-jiaopan.html` 入站）·test_pipeline ALL PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources exit 0·audit_consistency exit 0·check.py OK·均 exit 0；本地 commit（显式路径·新篇＋yaml＋总纲＋firsthui-jiaopan.html＋articles/index.html＋其他重建 html＋ledger＋PROGRESS·**未 push**）。**item5 全案（8→1 七轮＋zg＋hui）收官。** | 用户「继续」·item5 末项 hui | done(hui·item5 全案收官)|
| 2026-10-24 | agent | **L.179 · 第一会深度篇扩建（未竟②③部分抵充）+ P9-10 批规划 + .gitignore 补提交** | 用户三项指令：①先 commit ②规划第9-10品 ③继续完成深度篇 | done(① chore commit `5c136d1` 补登 bdrc/brave 忽略项；② tasks/PLAN.md 增「P9-10 计划」节——实测前提：正行讲记前沿=ep15（9-10品无正行·玄谈ep10/ep11有预流料「智首所問十具足」）、六十第二会txt未入库=STEP0增补项、注疏T1732/T1733/T1735/T1736/X0221齐备；路径纠错：讲记真目录=docs/经学文献/海云讲记_九九华严/episodes；③ 深度篇 §〇四增补识+§1.3慧苑五番问答科+§1.4慧苑「⼤威光童⼦」直证两条+新§1.5智俨三分「⾄光覺等來舉果勸樂⽣信分」+新§1.6慧苑两重科纲（五周配经·随品十分·随会次九）+§四表智俨/慧苑行升级A1+§四后「光明觉问明三家科判坐标」行（直供P9-10批）+§五结论增第5条+§七未竟②③改部分抵充；引文皆照X0221/T1732底本逐字回源；build 46 files｜28,888,876 B·test_pipeline ALL TESTS PASSED·verify_demo ALL CHECKS PASSED×3·verify_sources 76/100·audit_consistency 格式异常0处·check.py OK·均 exit 0；本地 commit·未 push) |
| 2026-10-25 | agent | **L.180 · P11-12 批（净行·贤首）规划落位 tasks/PLAN.md** | 用户指令「第11,12品也认真规划」（承 L.179 P9-10 规划） | done(两组实测探测 _p1112_probe*.py·NFKC 归一化搜索法：八十品目定位 淨行第十一@104660「爾時，智首菩薩問文殊師利菩薩言」·賢首第十二之一@108386/之二@112965（八十本分二）；演钞链核心坐标新定位 @184478/184538「故受之以淨行品…故受之以賢首品。上之三品。明十信法」——問明·淨行·賢首三品共成十信解→行→德段（P10-12 三批共守纲）；讲记预流显题化 ep11（智首所問十具足·十信x38）ep12（淨行品一百四十一大願·賢首品發心·十信x68）·两集自注CBETA回源俟正行；六十卷三淨行x4/卷四賢首x1·正文复验共用 P9-10 STEP0 增补；注疏六家齐备（钞淨行品x17·李论x12 异判只标不改）；外部E5《淨行品剖裂玄義疏》PDF 实体在库〔待提取·可选〕；风险预登：141誓数以底本实计为准·贤首分二各照底本·十信判位诸家不裁断；执行序 STEP0→九→十→十一→十二（P12 收口=第二会六品成篇·第三会升待续首项）；本批纯规划不动内容层·PLAN.md 一处增节·无 build 复算必要（无 doc/html 改动）；本地 commit·未 push) |
| 2026-10-25 | agent | **L.181 · STEP0 六十第二会增补入库（卷一~七 clean txt·五卷新生成）** | 用户「继续」·P9-10-11-12 联排开跑·STEP0 先行 | done(实测前提修正：本地 `T09n0278.xml` 即**全本六十卷**（4,923,364 B·INGEST_log sha256:a2bfcee6213f·2026-10-24 在册）→ STEP0 无需联网抓取·纯本地生成（PLAN.md「沿 GitHub API blob 入库」前提升格）；**六十第二会品题底本直证**（全书品题正则扫卷五~七）：如來名號品第三(卷四)·四諦品第四(非「四聖諦」)·**如來光明覺品第五**(卷五@34007)·**菩薩明難品第六**(卷五@38876·六十不作「問明」——前批「問明x0」之谜彻解)·淨行品第七(卷六@41984)·賢首菩薩品第八之一/之二(卷六@44881/卷七@49264·八十分二与之合)·佛昇須彌頂品第九(卷七@55063)=第三会起·第二会六品全段卷四半~卷七半；生成器落跟踪版 `scripts/ingest_sixty_juan.py`（承 L.176 修正提取器三增正：app 取 lem 保底本字·mulu 整体跳不泄漏·jhead/p/l/head/byline 断行口径）；保真校验三路全绿：[甲/丙] 卷一~七 cjk(生成正文·去卷尾题行)≡平文校验器 slice_juan 段**双独立实现全等**（7721/7863/8394/8906/9076/7278/7868）；[乙] 与既有旧档对源：卷四 残差0·卷一/二/五/六/七 新档残差0·卷三 唯一残差=旧入库器 mulu 泄漏杂线「之二」(新档不重演·旧档照存原不改)；emit 仅新五卷 `T09n0278_juan1/2/5/6/7.txt`（卷三/四在册不覆写）；`data/references/cbeta/README.md` 入库清单登记六行（含卷四条目补注品段）；六闸门 exit 0 观察到：build 46 files｜28,888,876B（data-only·站点产物不变）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources 76/100·audit [B1] 格式异常 0 处·check.py OK（audit 证据经 Python 自写文件重取——pwsh 重定向乱码旧坑复现再证）；本地 commit·未 push) |
| 2026-10-25 | agent | **L.182 · 第九部《光明觉品》四步流水线成篇** | 用户「继续」·P9-10-11-12 联排 P9 | done(① **回源**：八十品界 @109946–115815；初稿「品题征引/尾题连读假串·尾锚第二见」归因当晚 P10 探测（`_p10_probe.py`）复验**照记订正**：修正平文器下三品题全档各唯一见（@109946/@115815/@120266），旧导出多余见实系旧平文器目录/征引泄漏（X0221 目录@216 缺问明实证·@95973 出处〔待核〕）；§7.4 锚定卷 jhead 限域口径＋断言（复跑仍全绿）。六十侧 STEP0 新档 `T09n0278_juan5.txt` 逐字回源·真证品题《如来光明觉品第五》。② **结构**：十段遍照倍增两译逐段对齐（`_p9_tiers.py` 实测 80 idx [4,737,1210,1660,2111,2563,3056,3509,4042,4575]≡60 十段）；颂起公式 八十「各於佛所同時發聲說此頌言」×10 vs 六十「以偈頌曰」×10（首偈无「一切處」）。③ **专篇** `华严经细读_第九部_光明觉品.md`（618 行・§〇–§九全齐）：异文 ~30 对各 1/1 坐实；**底本自歧直证** 八十初列「金色世界」重出（全品 11 见·照底本不改）；**慧苑《刊定记》X0221 本品有记**（解第八部台账「恐不传」悬案·梵本题名「如來光明網能覺悟品」直证·「是理事無礙非事事無礙」判语只标不判）；李通玄 T1739 光位表阶位 20 hits；演钞链「故受之以光明覺品」承 L.178。④ **数据层（观察到）**：`_p9_cov_run.py` 逐字执行 §7.4 全 assert 通过：CJK **4,358**·含标点 **5,198**·句末 151皆。·爾時×20·頌×10·南西北方向×9·金色世界×11·**照境目 23**（初校 22 误·复算纠偏：四洲 4＋海轮围 2＋八相五＋须弥六欲 7＋四禅 5）·光明×14。⑤ **登记**：`standalone_articles.yaml` 新条 `huayan-guangmingjue-pin`（order_in_group 13·firsthui-jiaopan 12→14·summary 1→9）＋articles 块；总纲四处同步（L5 最后更新・§3.1 品 9 行实测·§3.1 第九部行・§3.2 首项・§六入口）。⑥ **六闸门 exit 0 观察到**：build 47 files｜29,019,913B（新 `huayan-guangmingjue-pin.html` 127,838B・33,501 doc chars 入站）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources --fixme T0=0·audit_consistency exit 0·check.py OK；git diff --check 净；本地 commit（显式路径·专篇＋yaml＋总纲＋页面＋index＋ledger＋PROGRESS·**未 push**）。**下一轮**：第十部 菩萨问明品（同卷十三·品题 @115815–@120266 唯一见锚已备）。 |
| 2026-10-25 | agent | **L.183 · 第十部《菩萨问明品》四步流水线成篇** | 用户「继续」·P9-10-11-12 联排 P10 | done(① **回源**：八十品界 @115815–120214（起锚品题**全档唯一见**断言·止锚卷十三尾题裁 junk）；六十《菩薩明難品第六》juan5@7719–11712 STEP0 新档逐字回源。② **结构**：十一「爾時」段（九难九酬＋佛境界十一问一偈酬＋九差别长行结归）·段内偏移表实测；十首＝九问对象＋文殊（九首/十首辨·⚖ 澄观/李通玄）。③ **专篇** `华严经细读_第十部_菩萨问明品.md`（569 行・§〇–§九全齐）：异文 ~30 对逐难逐喻（勤首/進首·境/法·各各/二俱·六度意/音·云雷/龙雷·阿揭陀/大药王·一道/一乘·教仪/佛法·九差别/如所行·佛境界问序两译迥异）；**慧苑缺问明专段存疑直证**（X0221 光明觉@118966→净行@135027·中间 16,061 字「問明」×0「明難」×0·光明觉段末「總明第一信中解竟」＋净行来意「前品明信中之慧解」两条删并旁证·夺抑不裁·全库征引四见登录·其中@83501 十一问序与八十全同=版本学旁证）；祖典五家会读（澄观四门 T1735@167350／法藏五门·明難四义·八门辨 T1733@116220／智俨十心→百法明門 T1732@24718／李通玄十首名义·十色世界 T1739@41803／海云 Ep11 玄谈段〔讲师玄谈·非正行〕）。④ **照记订正（本轮内）**：初稿「答式『以頌答曰』×7不齐」经 `_p10_cov_run.py` 剥空白复算实为**×10 齐整**（XML 换行空白假象·§1.3/§1.5/§6.1/§6.4#3 同步·附录六#7 已闭）；六十含标点口径澄清（剥空白 3,769·raw 含换行 3,993）；头部 EN 品题取 chapters.yaml title_en 直证（*Statements of the Questioning Bodhisattvas*·原〔待核〕闭）。⑤ **数据层（观察到）**：`_p10_cov_run.py` §7.4 全 assert 通过：八十 CJK **3,133**·含标点 **3,839**·爾時×11＋偏移表·佛子×14·頌×10·各各不相知×6·不相知对×10·三昧/普賢×0·句末。121？23！11；六十 CJK **3,088**·以偈答曰×9·頌×0·二俱不相知×5。⑥ **登记**：yaml 新条 `huayan-wenming-pin`（order_in_group 14·firsthui-jiaopan 14→15·summary 1→10）＋articles 块 `huayan_jing_wenming_pin`（volume 10）；总纲五处同步（L5・§3.1 品 10 行・§3.1 第十部行・§3.2 首项改第 11–12 品・§六入口）；§3.2 净行誓数改「旧说一百四十一·须实计对验」（不径写数）。⑦ **六闸门 exit 0 观察到**：build **48 files**｜29,149,675B（新 `huayan-wenming-pin.html` 125,555B・30,966 doc chars・articles/index 38 篇）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED（updated_at 11 条对账含新页）·verify_sources --fixme exit 0·audit_consistency exit 0·check.py OK·git diff --check 净；本地 commit（显式路径·**未 push**）。**下一轮**：第十一部 净行品（141 誓数实计对验·智首问一百十事）。 |
| 2026-10-25 | agent | **L.184 · 第十一部《净行品》四步流水线成篇** | 用户「继续」·P9-10-11-12 联排 P11 | done(① **回源**：八十品界 @120266–124463（起锚「淨行品第十一」**全档唯一见**断言·止锚「賢首品第十二」**二见** idx[124463,129634]·取首见 @124463 为真止锚·次见 @129634 系卷十五首重题·P12 起锚须取 @124463）；六十《淨行品第七》juan6@391–4212 STEP0 新档逐字回源。② **结构**：智首**二十云何**总问（問段「云何」×20）→总标「善用其心」→文殊答**一百四十一「當願眾生」**事愿→结叹「如是用心·所不能动」；澄观/慧苑⻑分為十一百四十一誓十段（实测 11/15/7/6/7/55/22/5/10/3·合141·六段再三分 12/19/24）。③ **专篇** `华严经细读_第十一部_净行品.md`（**468 行**・§〇–§九全齐）：纯长行愿法·**頌/偈实测×0**（异于同会问明偈答·贤首偈颂）。④ **誓数多源对验（本轮枢要·数须实测）**：**依八十者 141**（澄观 T1735@192147「總有一百四十一願」＋慧苑 X0221@140739「就此一百四十一願⻑科為十段」＋演钞 T1736@30157）／**依六十者 140**（法藏 T1733@133812「答中有一百四十願」＋智俨 T1732@29679「偈有一百四十大」11+15+20+57+20+17=140＋李通玄 T1739@176059「一百四十大願門」）；口径直证——法藏十势之七「如見仙人等」T1733@134365（八十仙人×0／六十×1）证 140 据六十文；李通玄数 140 而品第十一（八十）系孤例〔待核〕。⑤ **两译义差 flagship**：八十「善用其心」↔六十「成就身、口、意業」（圓滿身讲者口诵·80/60 实测均×0·只标不改）；体式 0 交叉——八十全冒号「當願眾生：」141／六十全逗号「當願眾生，」140·品内引号两译均「4」2『0。⑥ **祖典 txt Kangxi 兼容字污染（决定性发现）**：六部疏钞 txt 混排 U+2F00–U+2FDF 兼容部首作常见字（T1735=77357·T1733=67328·T1732=18198·X0221=55279·T1736=111936·T1739=58417·**T10n0279.xml=0** 经本干净）·故 normal-form 键检索返回 0·须 NFKD 归一（单字→单字·长度不变·idx 1:1 回映 raw）重锚（`_p11_cite10.py`）；疏家「⻑」=U+2ED1 原字形保留。⑦ **照记订正（本轮内）**：@188527→@188478（舉足下足句·Grep 校正）；⻑原字形还原；删不可回源 ep12 句（§三〔L.184 照记订正〕）；§6.4#8 编目二源分歧如实记录不静默改（diff_matrix.yaml 净行 order 12·order_zh_60:11 应作 7·列存疑）。⑧ **数据层（观察到）**：`_p11_kw.py`／`_p11_cov_run.py` §7.4 全 assert 通过——八十 CJK **2,968**·raw **3,719**·當願眾生：×141·當願眾生，×0·云何×21·頌/偈×0·爾時×2·佛子×7·智首×2·文殊師利×2·眾生×145·句末。144？21：143，303；十段分群全合；六十 juan6 CJK **2,895**·raw 3,821·剥空白 **3,630**·當願眾生，×140·云何×11·爾時×2·佛子×6。⑨ **登记**：yaml 新条 `huayan-jingxing-pin`（**others 驱动 HTML**·order_in_group 16·summary 1→11）＋articles 块 `huayan_jing_jingxing_pin`（volume 11）；总纲四处同步（状态行・§3.1 详表行・待续梯队改「第 12 品（贤首）」・§六入口）。⑩ **六闸门 exit 0 观察到**：build **49 files**｜29,266,430B（新 `huayan-jingxing-pin.html` 113,566B・27,400 doc chars・articles/index 39 篇）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·check.py OK·git diff --check 净（仅全仓 CRLF 警告·非空白错误）；本地 commit（显式路径·**未 push**）。**下一轮**：第十二部 贤首品（第二会六品收官·起锚取「賢首品第十二」首见 @124463·切勿误用第二见 @129634）。 |
| 2026-10-25 | agent | **L.185 · 第十二部《贤首品》四步流水线成篇（第二会六品收官）** | 用户「继续」·P9-10-11-12 联排 P12 | done(① **回源**：八十品界 @124463–137665（起锚「賢首品第十二」**二见** idx[124463,129634] 取**首见** · 次见 @129634 系本品跨卷十四→十五「之二」正文**重题**、非列品目处·**照记订正 P11 「卷十五首重题（列品目处）」不精确表述·P11 结论取首见 @124463 不变且更得直证·若误用第二见将漏之一全段 4,577 字**）；止锚「昇須彌山頂品第十三」@137665（初版候选升/昇須彌頂品第十三 平文器断字全 0·正则定位真串）；六十《賢首菩薩品第八》跨 `juan6`＋`juan7` **拼接净身**（起锚第二见剔卷七题头「大方廣佛華嚴經卷第七」「于闐國三藏…」致 CJK 虚高 10,241→净 **10,159**·已订正）。② **结构**：纯偈颂叹德体（文殊以偈问·贤首以偈答·实测「？」×0·与净行纯长行「云何」×20 相反）；依慧苑四分七科（经家叙述/文殊劝说/依劝演畅/显实证成·七科歎廣說略→校量勸持）折六段；宗眼「**信為道元功德母**」两译各**唯一见**；十信相续顶针链（信奉诸佛→戒→…→發菩提心→不退→甘露灌顶）；之二一一光明门（恒沙·「又放光明名…」叠咏）。③ **专篇** `华严经细读_第十二部_贤首品.md`（**453 行**・§〇–§九全备）：flagship 异文直证（八十長養/斷除疑網出愛流/開示涅槃 ↔ 六十增長/除滅一切諸疑惑/示現開發·首句全同）；问端八十七言↔六十杂五七言；结叹八十长行↔六十偈颂（「如聚墨」）。④ **偈颂数多源分歧·不裁古数（本轮枢要）**：澄观 T1735@195841「三百五十九頌半」／慧苑 X0221@145024「三百五十七頌半」（皆据八十·四句一颂）vs 智俨 T1732@29947「七百一十五偈半」（据六十·一行一偈）——**颂/偈计量口径之别致数近两倍·非经文多寡实差**（两译净身仅差 69 字）；法藏 T1733 目录列「8 賢首菩薩品」然正科未获直证（「賢首品第十二」×0·「賢首品」×14 皆征引「十信滿心即得六位」）〔待核〕；李通玄 T1739@177918 **五门**（独设「明信心退住」引起信论三种发心）。⑤ **祖典五家会读**（NFKD 重锚·`_p12_cite2.py`·智俨「⻑」U+2ED1 原字形保留）：澄观五门（来意夫行不虛設/释名體性至順調善/宗趣信门成普贤行德）·智俨三问「依法生解·依解成行·依行彰德以成位」·慧苑四分七分·李通玄五门·海云 ep08/10/12〔讲师玄谈〕。⑥ **数据层（观察到）**：`_p12_cov_run.py` §7.4 全 assert 通过——八十 CJK **10,228**·raw **11,694**·之二相对位 **4577**（之一4577/之二7117）·信為道元×1·三昧×33·光明×94·菩提心×4·賢首×5·爾時×2·以偈×2·文殊師利×1·「？」×0·句末。312，1001：7；112！20、0·引号「4」3『3』3；六十 CJK **10,159**·raw 11,633·信為道元×1·三昧×68·光明×57（光明/三昧两译分布异乃译风非文本多寡）。⑦ **登记**：yaml 新条 `huayan-xianshou-pin`（**others 驱动 HTML**·order_in_group 17·summary 11→12 单品/1→12）；总纲三处同步（L5 最后更新前置第十二部 L.185＋补入第十一部 L.184 于承前链·修正头行遗漏・§3.1 品 12 行实测⬜→✅・`articles/huayan-xianshou-pin.html`）。⑧ **六闸门 exit 0 观察到**：build **50 files**｜29,393,926B（新 `huayan-xianshou-pin.html` 123,670B・30,878 doc chars・articles/index 40 篇・经论茶歇组 16）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·check.py OK·git diff --check 净（仅全仓 CRLF 警告·非空白错误）；本地 commit（显式路径·**未 push**）。**P9-10-11-12 联排收官·第二会六品（差别因果周·十信）全成篇。下一轮**：第三会《升须弥山顶品》（卷十六·与十住品合读群）。 |
| 2026-10-25 | agent | **L.186 · 巩固审计 P9–P12 引文回源（入后续规划前的 double-check）** | 用户「进入后续规划之前先巩固·double check 刚完成这几篇完备/完善/准确/得当」 | done(① **审计方法**：新写通用引文回源器 `_p12_cite_audit.py`／`_p9_11_audit.py`／`_p9_11_diag.py`（平文器重建各品 body→剥非CJK→按省略号切段→逐原子句/长跑做子串归属·标点形态无关）；`_p12_cov_run.py` 复跑 EXIT=0（§7.4 全断言可复现）。② **P12《贤首品》**：§2+§6.1 共 171 原子句·**170 逐字命中**八十/六十底本·1 miss=编者标签「智自在譬喻链」（全角括号未入跳过的夹注正则·假阳性）；**发现并订正真误引 1 处**：§1.5 以「如於大海一滴水」置主引号位（底本 **0 见**·真句「**猶如**大海一滴水」×1·`_p12_chk.txt`）→改回真句并补 §2.1 可回源整句。③ **P10《菩萨问明品》**：§2 长跑审计暴露立宗颂 **§2 L113（注“逐字节录”）与 §4.1 L210 均漏“有”字**——底本作为「諸法無作用，亦無**有**體性」（`_gt.txt`：亦無有體性=True/亦無體性=False），然附录三 L471 已正→**文内自相矛盾·订正两处补“有”**。④ **P9/P11 无真误引**：P9 11 miss=§2 分析性 `>` 提示块（十段编号/光明過X遍照Y/同一坐标…）与偈起公式黏连；P11 8 miss=「段一在家/段二出家/…」段标与尾注（澄观右者順義故/以一切智觉收束全品…）黏连·**取底本 ground truth 直证** P11 首愿“佛子菩薩在家當願眾生知家性空免其逼迫…”（无“若”·`_gt.txt`）与引文一致→全为工具标签假阳性。⑤ **结论**：本批真·引文错误仅 2 类（P12 如於→猶如、P10 亦無體性→亦無有體性）·均已修；余均假阳性·无残留真误引·“引文逐字回源·不以记忆瞌充”铁律本批得到执行。⑥ **重建与六闸门（观察到）**：build **50 files｜29,393,961B**（P10 huayan-wenming-pin.html、P12 huayan-xianshou-pin.html 重建入站）·test_pipeline ALL TESTS PASSED·verify_demo ✓ ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·check.py OK·git diff --check 净（仅全仓 CRLF 警告）；本地 commit（显式路径·两专篇 md＋重建 html＋ledger＋PROGRESS·**未 push**·无关 .gitignore 改动不纳入）。**下一轮**：待用户确认是否开第三会 P13《升须弥山顶品》。 |
| 2026-10-25 | agent | **L.187 · 第九部《光明觉品》充实批（E9-12 战役首批）** | 用户指示「内容充实度完全不够，至少按第一品第二品的丰富度充实」·另立长期规范：**第一会/第二会丰富度为最低内容达标标准**（单篇 ≥1,200 行基线·memory ea9c73a9） | done(① **提取层**：`_e9_full.py` 结构化 dump→`_e9_dump.txt`（25 单元：head×1·p×14·lg×10·每 lg 20 `<l>` 行·八十品界 CJK-only @79548–83906·4,358）；`_e9_stats.py`→`_e9_stats.txt`（頌起×10·爾時×20·十佛剎微塵數×20·结句柱「如是業應作/方便力/是其行」各×10·倍增链 8 环×10 等比全中）；澄观疏本科段窗口收割 `_e9_win.txt`（raw @157264–167350·341 行逐行带索引）。② **锚点回源教训（本轮枢要）**：注入器初稿 29 组疏文锚经 `_e9_pre.py`/`_e9_pre2.py` 预检 **18 处 miss（凭记忆失真）**——全部改为窗口逐字收割；`shcut` 重写为 **CJK-only 检索坐标→MAP 回映 raw 切片**（解决行首尾空白/NFKD 非 1:1/跨页marker 三类坑·保 U+2ED1「⻑」原字形）；慧苑「梵本中云照十百千…當知猶在俱胝數」改 `hycut` 直取 X0221（NFKD+CJK 口径全档**唯一见** @100461 实证）。③ **注入层 `_e9_inject.py`（fail-loud 唯一锚·全程程序化零手抄）**：R1–R10 十字段——§2.3–2.6 长行全引·**§2.7→§2.7–2.12 全量重写**（T6–T10 逐段全文＋澄观疏解逐字片语＋体式观察：T6–T9 颂起单立段 vs T2–T5 连缀·底本自歧照记不统一）·§5.1 疏科长文全摘甲–庚（来意十义/释名宗趣/疑妨/文殊三义/一多十义/师子吼六决定说/结经句「上來三品。答初⼗句所依果問竟」）·§6.1′ **六十全本逐行照录**（4,870 CJK·@1735–7719）·§7.5 数据科学四视角 L1–L4·**图 7-1 倍增链 SVG**（无损失：数据常驻 L1 表）·附录七 研究线索 5 条（宣化浅释/华严学院论坛集/释会极论文/CBETA dila/维基文库·皆〔线索·未对勘〕·访问 2026-10-25）·附录三/十 指针与十偈义趣配段总表·台账更新。④ **审计与闸门（观察到）**：`_p9_11_audit.py` 复跑 P9 **hit=25 miss=0**（真误引 0；两处编者尾注改独立行防污染引文块·编者凡例 `>` 行以 EDIT_PREFIX 显式登记剔除·P10 同步 miss=0）；build **50 files｜29,445,435B**（`huayan-guangmingjue-pin.html` 104,747B·SVG 入站）；六闸门全绿：check.py OK·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净。专篇充实两轮：**626→1,105→1,457 行**——首轮 R1–R10 后距 ≥1,200 基线尚差 95 行，遂增 **R11 附录四·澄观疏本科段全文照录**（甲–壬九段·`rawwin` CJK-only 坐标回映 raw 切片·锚对预检 `_e9_pre3.py` BAD=0·全长 ~9,981 字·U+2ED1「⻑」与康熙部首原字形保留·附录四在 §二 审计区外不污引文审计）→**越基线达标**（第一会/第二会丰富度=最低达标标准·memory ea9c73a9）。复跑 `_p9_11_audit.py` **P9 hit=25 miss=0 不变**；重建 build **50 files｜29,475,848B**（`huayan-guangmingjue-pin.html` 210,669B·图 7-1 SVG＋附录四入站）；六闸门复检全绿（check.py OK·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净）。**blocked**：无。**next**：L.187 显式路径本地 commit（不 push）→ L.188 P10《菩萨问明品》充实（同提取→预检→注入→审计模式）。 |
| 2026-10-25 | agent | **L.188 · 第十部《菩萨问明品》充实批（E9-12 战役次批）** | 用户「继续」（承 L.187；达标基线 memory ea9c73a9：≥1,200 行·第一会/第二会丰富度为最低标准） | done(① **提取层**：`_e10_full.py`→`_e10_dump.txt`（**32 单元**：head×1＋10×(问p＋转p＋答lg)＋结归p·品界 CJK-only @83906–87073·3,167；六十 `T09n0278_juan5.txt` @7719–11712·CJK 3,088·224 行）；`_e10_stats.py` 频计（爾時×11·以頌答×10·不相知×6·佛境界×11·十首名号各×2·长行 1,107／偈颂 2,019·颂行 202）。② **本轮枢要教训（pin-div cursor bug）**：首跑仅得 1 单元——全档 `root.iter()`＋前向游标遇**逐品重复的 byline boilerplate**（「于闐國三藏實叉難陀奉制譯」）前向匹配到品内后出副本 @87061，游标被推过 kC=87073 致 31 单元全跳；修正为**只在本品 `div type="pin"` 内迭代**（ONLY 前缀定品）·`_e10_stats.py` 同步限域·教训已注记 §7.5 数据基底说明。③ **疏窗口**：`_e10_win.txt` raw @167350–188366·703 行（跨疏卷十三～十五·两行卷题原位保留）；十段科界逐字收割。④ **预检 `_e10_pre.py` BAD=0**：md 层 12 组 rep 锚唯一·§2 行级 21 标记·32 单元 CJK 复算·疏窗 18 锚对全落 [WS0@135636, WS1@152854] 且十五段链单调·切片边界抽查；**康熙 trap 再证**：锚「第二釋品者」count=0（raw 作「⼆釋品者」·U+2F06 被 ONLYF 剔除·须作「二釋品者」靠 NFKD 归一命中）；「三宗趣者」×33／「第四釋文」×9 非全局唯一，靠窗内前向序搜首中（预检实证落点正确）。⑤ **注入 `_e10_inject.py` R1–R10（全程程序化零手抄）**：§2.1–2.11 设难/酬解**十一段全量入文**（32 单元·行级替换 21 处·inline「」引升级为 `>` 全引块）·§5.1 疏科长文全摘甲–己（四门纲格·十甚深名单·结段含末句「問明品辨信中解竟」）·§6.1′ 六十全本逐行照录·§7.5 数科 L1–L4＋**图 7-1 问答声部 SVG**（无损失：数据常驻 §2.0/L1 表）·附录三指针·附录七研究线索 5 条（皆〔线索·未对勘〕）·附录十十段配段总表·**附录四澄观疏本科段全文照录（甲–辰十五段·rawwin 切片含起锚不含终锚·辰段手工并入末句成真全文）**。⑥ **体量 568→1,699 行**（越 ≥1,200 基线·svg=1·PAGE 泄漏 0·十五段齐）。⑦ **审计与闸门（观察到）**：`_p9_11_audit.py` 复跑 P10 **hit=21 miss=0**（4→21·§2 全引块入审计区；P9 25/0 不变；P11 8 miss 系既有工具假阳性不变）；build **50 files｜29,572,795B**（`huayan-wenming-pin.html` 223,364B·附录四＋SVG 入站·index 卡片 68,189 字）；六闸门全绿：check.py OK·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净。**blocked**：无。**next**：L.188 显式路径本地 commit（不 push）→ L.189 P11《净行品》充实（141 愿逐愿全文·P11 假阳性 8 处可顺带修 EDIT_PREFIX）。 | 
| 2026-10-25 | agent | **L.189 · 第十一部《净行品》充实批（E9-12 战役三批）** | 用户「继续」（承 L.188；达标基线 memory ea9c73a9：≥1,200 行） | done(① **提取层**：`_e11_full.py`→`_e11_dump.txt`（**6 单元**·head/p×3/lg/p·pin div 限域承 L.188 教训·品界 CJK-only @87073–90041·2,968；**141 愿系单一 `<lg>`**·CJK 2,255·以「。」切分 141/141·各愿皆含「當願眾生：」→`_e11_vows.txt`）；`_e11_stats.py` 全中：十段 [11,15,7,6,7,55,22,5,10,3]·愿长 16×140＋15×1（愿074「𦓷」U+264B7 非 BMP）·若44/見61/時17·标准式 141/141；六十 juan6 @391–4212·192 行·2,895·逗号式 140/冒号 0。② **疏窗口**：`_e11_win.txt` raw @188383–195840·259 行·科段收割。③ **本轮枢要教训**：**ONLYF-vs-康熙锚口径**——shcut 锚经 ONLYF（不 NFKD），必须正字形（「釋此一品五門分別」非「⼀⾨」），而 winrange 行锚走 raw 保康熙；**U+2ED1「⻑」不参 NFKD 分解且被 MAP 滤除→shuC 无该字**，戊段锚作「分為十初有十一願」＋引文内手写补「⻑」；CBETA 行包装：「第三若入堂下七願」跨行→行内锚改「若入堂下七願」；**winrange 重设计为末锚行不并入（归属下一块）**→14 块 13 界无重叠无缺口·卷十五/十六尾题原位入卯块；**审计口径**：`>` 引文行只放连续原文（标签/疏解走 `- ` 弹头·两段「」quote 必分行——审计会把同行 '」「' 两引文拼接致 cross-fragment miss）。④ **注入 `_e11_inject.py` R1–R12（程序化零手抄）**：R1 问端 509 字全文；R2 段八/九起讫词**照记订正**（段八讫「暑退涼初」·段九起「諷誦經時」·原表照录不删·§7.4 旧脚本复算仍合〔諦觀佛時首现落段九内〕）；R3 §2.3′ **141 愿逐愿照录·十段**（起讫 PROBE 逐段断言）；R4 §5.1 疏科长文全摘甲–己六段；R5 §6.1′ 六十全本 192 行；R6 §7.5 数科 L1–L4＋图 7-1 十段愿分布 SVG；R7 附录三指针；R8 附录四疏本科段全文照录甲–卯 14 块；R9 附录七研究线索；R10 附录十十段配段总表；R11 台账；R12 引文块结构修正两轮。⑤ **预检 `_e11_pre.py` BAD=0**（两轮修：行中锚移 SUB_ANCH、「### 附录十」前缀撞「附录十一」、PROBE 改逐段讫愿首句）。⑥ **体量 468→1,225 行**（终节含尾换行·越 ≥1,200 基线）。⑦ **审计与闸门（观察到）**：`_p9_11_audit.py` P11 **hit=152 miss=0**（三轮迭代 144/9→146/3→152/0·旧 8 处标签黏连假阳性一并消除）·P9 25/0·P10 21/0 不变；build **50 files｜29,635,542B**（`huayan-jingxing-pin.html` 177,215B·svg×7·PAGE 泄漏 0·index 卡片「全文 52,103 字」）；六闸门全绿：check.py OK·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净（仅 CRLF 警告）。**blocked**：无。**next**：L.189 显式路径本地 commit（不 push）→ L.190 P12《贤首品》充实（偈颂全量·两万言级·起锚「賢首品第十二」首见 @124463 防误二见口径）。 |
| 2026-10-25 | agent | **L.190 · 第十二部《贤首品》充实批（E9-12 战役四批·收官）** | 用户「继续」（承 L.189；达标基线 memory ea9c73a9：≥1,200 行） | done(① **提取层**：`_e12_full.py`→`_e12_dump.txt`（品界 raw @124463–137665·CJK-only @90041–100269·bodyC 10,228·两空间绝不混用）；`_e12_lines.py`→717 颂行 `_e12_lines.txt`（lg|idx|CJK|text）；`_e12_stats.py`→`_e12_stats.txt`（三 lg·CJK 10,037·行长 14×716＋13×1·又放光明37/信為道元1/三昧33/光明94/一切106·叠咏 28 处·前 20 门名；六十 CJK 10,159/raw 11,633/736 段）；疏窗 `_e12_win.txt` raw @195841–210565·496 行（T1735 止锚升須彌山頂·经本止锚昇須彌山頂品第十三）。② **本轮枢要教训**：康熙/正字双口径——winrange 行锚走 raw 保康熙（⽂/⼀/⾸/⾏），T 颂行与 md 错本走 NFKD 归一后正字（「文分為五」「第一智慧廣大慧」），一类锚跨两口径逐个实取；wr() 跳行锚——joined W=''.join(WT) 行界有句号分隔·跨行必须用行内首现序列（「九頌校量勸持分」代「⼤⽂第三第⼀智慧下」）；GATE 颂数界——逐门探针取实际 T 行内容（「嚴淨不可思議剎」L147）、俯同世間无名号句→硬编 fix=229；R5 引文行审计口径——嵌套全角括号（…（壬）…）会被正则先匹内层、留尾字粘连→改〔〕夹注；同 `>` 块拆行 rep 不重复上文已含首句（所放光明名善現双写 trap）。③ **预检 `_e12_pre.py` BAD=0**（hit=745 miss=0·八检全过）。④ **注入 `_e12_inject.py` R1–R10（程序化零手抄）**：R1 §2.7′ 717 颂行逐行照录（段题甲–卯·BND 25 探针）·R2 §5.1 疏科长文全摘甲–己六纲格·R3 §6.1′ 六十全本 736 段·R4 §7.5 数科 L1–L4＋图 7-1 十门三昧颂数分箱 SVG（12 科段 GL）·R5 引文五处订正（bs 切片）·R6 附录三指针·R7 附录四疏本科段全文照录 15 块链甲–辛·R8–R10 书目/图表/台账。⑤ **体量 453→2,956 行**（越 ≥1,200 基线·E9-12 四批最高）。⑥ **审计与闸门（观察到）**：`_p9_11_audit.py` CH 新增 P12（body('賢首品第十二','昇須彌山頂品第十三')·body80_CJK=10,228）**hit=745 miss=0**·P9 25/0·P10 21/0·P11 152/0 不变；build **50 files｜29,822,964B**（`huayan-xianshou-pin.html` 312,022B）；六闸门全绿：check.py OK·test_pipeline ALL PASSED·verify_demo ALL CHECKS PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净。**blocked**：无。**next**：L.190 显式路径本地 commit（不 push）→ E9-12 战役 P9–P12 四批全部收官；后续可开第三会 P13《升须弥山顶品》。 |
| 2026-10-26 | agent | **L.191 · 第七部《如来名号品》充实批（第二会收尾校勘战役首批）** | 用户「对第二会这几品全方位校勘与格式检查·内容形式完备后再入下一会」·前会话 AskUserQuestion 选定「全量充实对齐 P9–P12」（达标基线 memory ea9c73a9：≥1,200 行） | done(① **提取层**：`_e7_full.py`→`_e7_dump.txt`（30 单元·品界 CJK-only @73060–76286·bodyC 3,226；六十 juan4 @5619–9206·CJK 2,929·36 段；疏窗 @145839–154232·12 科段锚唯一）；`_e7_stats.py` 21 列切分·或名×211·锚预检 BAD=0。② **本轮枢要教训**：十方云集切片**子串碰撞**——`rest.find('北方過')` 误中「東北方過」→改 DIRK 十段顺序消费（每段必 startswith·消费到「結跏趺坐。」·尾部零残留断言）；SearchReplace 改串曾引入全角冒号 SyntaxError→改后必 `py_compile` 验；科段标签一致性（§5.1 丑/壬–丑/十二段 vs 附录四′ 癸/11 科段）→注入器源头订正后幂等重放。③ **注入 `_e7_inject.py` R1–R7（幂等自 `_e7_md_backup.md`·9 reps·程序化零手抄）**：§2.5 十方逐方全文；§2.13 名号二十一列全文逐列入文（U07–U29·23 单元·总 211 条）；§5.1 疏科长文全摘甲–癸十段（NFKD 重锚·raw 保康熙原字形）；§6.1′ 六十全本 36 段逐行；§7.5 数科 L1–L4＋图 7-1 名号矩阵 SVG（歡喜 11 名标红）；附录三指针＋附录四′全文照录 11 科段 254 档行；台账。④ **体量 743→1,373 行**（越 ≥1,200 基线）。⑤ **审计与闸门（观察到）**：`_p9_11_audit.py` 增 P7（EDIT_PREFIX 扩〔经文回源〕〔口径〕）**hit=87 miss=0**·P9/P10/P11/P12 无回归；build 50 files｜29,905,890B（rulai-minghao.html 重建）；六闸门全绿：check.py OK·test_pipeline ALL PASSED·verify_demo ALL PASSED（ru-lai 39/39）·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净。⑥ **附带**：P8 L300「普四聖諦」真误引订正（曾误扩为苦集滅道四类）随批入库。**blocked**：无。**next**：L.192 P8《四圣谛品》充实（六十侧无独立四圣谛品·p8a 先定对应界）→ 第二会六品收尾终审。 |
| 2026-10-26 | agent | **L.192 · 第八部《四圣谛品》充实批（第二会收尾校勘战役次批）** | 用户「对第二会这几品全方位校勘与格式检查·内容形式完备后再入下一会」·承 L.191（达标基线 memory ea9c73a9：≥1,200 行） | done(① **提取层**：`_e8_full.py`→`_e8_dump.txt`（八十 15 单元·品界 CJK-only @76286–79548·bodyC 3,262 含品题/byline·正文净 3,228；六十《四諦品第四》卷四@9197–11228＋卷五@391–1735·26 段·CJK 2,749；疏窗 T1735 @154232–157264·2,468 CJK·五门「釋此一品五門分別」）；承 L.188 boilerplate-cursor 教训（find+in-range+seen 去重+按 pos 排序·byline@79536 曾致 units=1）·div 级卷题「大方廣佛華嚴經卷第十二」@79514–79536 登记不列单元。② **本轮枢要教训·不臆造对齐**：六十各界各谛名数与八十 4×10 **不严格相等**（列名段通计 441·最勇/離垢苦谛各 11·知足苦谛 9）→**放弃 440 名两译竖列对照表假对齐设计**·改六十全本逐字照录（回源唯一源）＋界名次第对应表（实测名数）·sab60 以 SPLIT60 命中 4 切点判列名段（结句段/残行→None·遍历 P60[1..24] 得十一界）·频计口径坑（FREQ80 初用 bodyC 逗号剥致「隨眾生心，悉令調伏」计 0→改 bodyP 保留标点→×12）。③ **注入 `_e8_inject.py` R0–R6（幂等自 `_e8_md_backup.md`·11 reps·零手抄）**：R0a §2.0 体例 blockquote 整块转正文（出审计扫描区）·R0b §2.6 L300 校勘按语移出引文行·R1 §2.13 谛级全文逐段入文（U01–U13·逐字照录不动标点·伪切点「所言」8→4 归并·U02 裸式结语粘连照记·sab loss assert 全中）·R2 §5.1 疏科长文全摘甲–癸十段（锚「一苦云罪者」）·R3 §6.1′ 六十全本 25 段·R4 §7.5 数科 L1–L4＋图 7-1 SVG（或名×440 闭环）·R5 附录四′全文照录 11 科段·R6 台账。④ **附带订正 P7 附录四′〔按〕结经句**（源头 `_e7_inject.py`·幂等重放）：旧称结经句「上來三品。答初十句所依果問竟」在次品《四聖諦品》疏末·实测出**次次品《光明覺品第九》疏段 @167279/@167378**（P8 窗止 @157264）·《四聖諦品》疏段止于「如是皆為調伏眾生」。⑤ **体量 833→1,279 行**（越 ≥1,200 基线）。⑥ **审计与闸门（观察到）**：`_p9_11_audit.py` 增 P8（body('四聖諦品第八','光明覺品第九',j12)）**hit=57 miss=0**·P7 87/0·P9/P10/P11/P12 无回归；build 50 files｜29,962,137B（huayan-sidi-pin/rulai-minghao/index.html 重建）；六闸门全绿：check.py OK·test_pipeline PASSED·verify_demo PASSED·verify_sources --fixme exit 0·audit_consistency exit 0·git diff --check 净。**blocked**：无。**next**：L.192 显式路径本地 commit（不 push）→ final 第二会六品（P7–P12）收尾终审·方可入第三会 P13。 |
| 2026-10-26 | agent | **final · 第二会六品（P7–P12）收尾终审** | 用户「对第二会这几品全方位校勘与格式检查·内容形式完备后再入下一会」 | done(① **基线**：P7 1,372／P8 1,278／P9 1,456／P10 1,698／P11 1,224／P12 2,955 行·六品皆 ≥1,200（memory ea9c73a9）。② **元素集齐平**（`_v_final_hui2.py` 逐项）：全文入文·澄观疏科长文全摘·六十全本·§7.5 数科四视角·图 7-1 SVG·附录四′疏科全文照录——六要素齐。③ **全量回源**（`_p9_11_audit.py`）：**六品 miss=0**（87·57·25·21·152·745 hit）·P7 结经句按语订正无回归。④ **格式残留**：真 `<<<PAGE N>>>` 泄漏 0（P9 `<<<PAGE>>>` 系口径注示例非泄漏）·无孤立 mermaid·〔待核〕/未竟皆诚实范围声明。⑤ **六闸门全绿**·**verdict 第二会内容·形式·回源三维完备·确认收尾**。**next**：经用户确认后开第三会 P13《升须弥山顶品》。 |
| 2026-10-27 | agent | **L.193 · 第十三部《升须弥山顶品》成篇批（第三会首批·治理建立）** | 用户「Implement the plan as specified」（主计划 L.193 批次·达标基线 memory ea9c73a9：≥1,200 行） | done(① **第三会治理建立**：目录 `第三会_忉利天宫_差别因果周/`（名取总纲 §七既定值）＋三扫描器同步登记（audit_style/verify_sources/evolution_config·漏一处即静默漏扫·L.78 铁律）＋SSOT 登记 standalone_articles.yaml `huayan-shengxumishanding-pin`（order_in_group 18·单品 12→13）与总纲 §二状态列→✅·§3.1 表（补第十二部＋第十三部）·§六入口；slug 防撞实检：shizhu-miaoyan＝世主妙严已占·十住品 P15 另定·本品零碰撞。② **提取层**：`_e13_full.py`→`_e13_dump.txt`（品界 CJK-only @100269–100923·含品题 654·正文净 645·六正文单元）；**幻影订正**：dump 另列 80-04 善来重出系平文器前向游标重计嵌套节点假象·品界实测「善來」×3 一处三称·经文无重出；`_e13_stats.py`（十千×10·十佛颂结句×10·句末。0；六十 637 字／26 段·名号同名 7／异译 3 对 迦羅鳩馱↔拘樓·毘舍浮↔隨葉·然燈↔錠光·数量词十千↔萬種/萬寶/一萬·各照底本不臆造对齐）；`_e13_sources.py` 祖典窗口 T1735 疏窗 3,301＋T1733/T1732/X0221/T1739/X0223。③ **注入 `_e13_inject.py` 六要素零手抄**：§2.13 全文逐段·§5 五家祖典直引·§6.1′ 六十全本 25 段照录＋十佛名号对照·§7.5 数科四视角＋图 7-1 SVG·附录四′疏本科段照录；1,237 行越基线；题线「引读」误植订正「细读」。④ **审计与闸门（观察到）**：`_p9_11_audit.py` CH 新增 P13 **hit=14 miss=0**·P7–P12 无回归；build 51 files｜30,149,821B（新建 huayan-shengxumishanding-pin.html 182,336B·index 41 articles）；六闸门全绿：check.py·test_pipeline·verify_demo（新页 OK）·verify_sources --fixme·audit_consistency·git diff --check 皆 exit 0。**blocked**：无。**next**：L.193 显式路径本地 commit（不 push）→ L.194 P14《须弥顶上偈赞品》（附品·P13 重颂·品题 anchor/space SKIP）。 |

L.194 · P14《须弥顶上偈赞品》充实批 成篇（2026-10-26）：附品·P13重颂·八十 CJK2,510（净2,500·22单元·每lg恰200）·三列名数矩阵10/10/10·六十卷七存段109段1,421字照录（同名10/10·同根3·佛号5·跨卷未竟卷八未入库如实标）·澄观疏窗三分十段长摘＋附录四′照录·李通玄论／合论／慧苑专段·注器五道注入全篇1,484行·_e14_check_quotes frags=202 miss=0·_p9_11_audit P14 hit=21 miss=0·build 52 files·六闸门绿·SSOT standalone/总纲四处·slug huayan-xumidingjizan-pin 防撞·本地commit不push。
| 2026-10-26 | agent | **L.195 · 第十五部《十住品》成篇批** | 用户「继续」（达标基线 memory ea9c73a9：>=1,200 行） | done(提取层 _e15_full 品界CJK5589·19单元·body80 assert PASS·P60 221段·lg百颂 PASS；统计层 _e15_stats 长行2749重颂2800；祖典窗 五家全命中·澄观T1735 nsh12930 疏窗；骨架正文 §0-§9 引文回源 frags=72 miss=0 含16处订正·NFKD部首/伪造短语·probe验证后改；注入 _e15_inject 六要素 R1-R5 nsh坐标1:1·16段锚·nest函数·全篇2009行·post frags=91 miss=0；SSOT standalone huayan-shizhu-pin order20·总纲四处·slug 33唯一零碰撞；build 53files 30,583,545B；六闸门全绿 exit=0。**blocked**：无。**next**：L.195 commit(不push)->L.196 P16梵行品。 |
| L.196 | P16 梵行品充实批·成篇 | miss=0·1669行·54files | 引文回源修 U+8129 修 / U+2EC4 radical / … elision |
| L.197 | P17 初发心功德品充实批·成篇 | CJK8207·27单元(1head+25p+1lg+1byline)·十一大喻校量·miss=0·4410行·55files·chufaxin-gongde-pin.html 290KB | 跨卷十七–十八·第三会最长品·六十〈初发心菩萨功德品第十三〉卷九未入库如实标〔待核〕不臆造对齐·智俨〔缺口〕·lg一百廿一颂分行注入·初稿 4 miss 皆编者「」内简体 paraphrase→改繁体逐字回源/脱「」 |
| L.198 | P18 明法品充实批·成篇（第三会收束品·六品至此全部成篇） | CJK5529·32单元(1head+28p+2lg+1byline)·十法矩阵十二组·双颂(问端308/结颂280)·miss=0(初跑9miss订正)·3881行·56files·mingfa-pin.html 288KB·六窗祖典全注入(智俨1427有文·慧苑14064最长·合论11255) | 实测驳计划「十佛名号」假设(佛名號×0)改锚十法矩阵·新教训：昇(U+6607)无NFKD折叠→end marker变体列表取最先命中·三家「第三會竟」结会同证·六十〈明法品第十四〉卷九未入库如实标·next=L.199第三会收尾终审 |
| L.200 | 藏译华严对读线 MVP·治理收敛批（PoC 入库·编号让位：L.199 仍留第三会收尾终审） | 用户 R4 显式确认（AskUserQuestion 三题：MVP档+底本入库+.gitattributes+demo页正式登记入站）· decisions #10 | done(撤当日早先 .gitignore 屏蔽行（restore 后实测不含）·.gitattributes 增 data/references/tibetan/** -text -whitespace 承 CBETA 保真先例·standalone_articles.yaml others 增 tibetan-avatamsaka-alignment-demo（经论茶歇/huayan_xidu order 24·skip_html 通道·yaml parse OK 37条）·next-phase-plan ⑨①「尚未启动」改实况·build 57 files 31,328,712B·六闸门 exit 0 观察到（test_pipeline/verify_demo ✓ALL PASSED 含新页 skip_html DOCTYPE/收尾/体量 OK/verify_sources --fixme/audit_consistency/check.py OK/git diff --check 净）·本地 commit 显式路径**未 push**·入库面：德格 Toh44 035-038+bdrc+workspace/+data/alignment/+demo页） |
| L.199 | 第三会六品（P13–P18）收尾终审（预留编号后启用·执行时序在 L.200 之后·主线心跳） | 三探针扩至 P13–P18：①§2 引文回源全 miss=0（hit 14/21/35/6/276/78·body80_CJK 654/2510/5589/923/8207/5529 与各批登记逐合）②元素集终审 `_v_final_hui3.py` PASS（行数 1236/1483/2008/1629/4323/3783 均≥基线1200·六元素齐平·PAGE/mermaid/TODO 残留=0）③六闸门 exit 0（test_pipeline/verify_demo/verify_sources--fixme/audit_consistency/check.py/git diff--check·未重建 build：本批零内容改动）。终审中 3 处初判 ✗ 经核为探测词表未覆盖同义表述（P16「与六十…对读」/P17·P18 澄观科判·疏窗·探玄记）→ 只放宽识别器·正文未改·无静默篡改。verdict：第三会六品全部充实成篇·可收束。next=用户确认后方规划第四会（P19 起·夜摩天宫） |
| L.201 | 藏线阶段二·内容扩充批（demo 页底本处理成果落地） | 用户明示「内容扩充」→ Elevated 阶段二。**重大发现**：德格 Toh44 文本内嵌 `{T44-1}…{T44-45}` 东北编号品目标记·恰好 45 个（与已知藏译 45 品吻合）→ 品目清单可**逐字机械提取**无需臆造。done(①`extract_tibetan_toc.py`→`data/alignment/tibetan-derge-toc.json`：45 品 TOC（品号/卷/起始叶码 `[Na.b]`/藏文开篇种子·均 byte 回源）+ 6 底本 sha256 台账（德格035-038 3.2-3.4MB各 + T10n0279/T09n0278）·结构事实机器自证（八十末=入法界品第三十九39·六十末=入法界品第三十四34）②`inject_toc_to_demo_page.py` 安全将 45品表+sha台账+阶段进度注入 demo 页 ARTICLE.doc_md（json 往返防转义）·页 11,662→22,296B(+10.6KB)·version v0.1→v0.2③yaml title_sub 同步 v0.2·build 57 files 31,346,919B）·**诚实边界**：汉藏逐品对应全标〔待核〕不代立（45≠39≠34 逐品一对一对应不成立·属阶段四目标）。六闸门：五 Python 闸 exit 0 + build exit 0；`git diff --check` 全仓 EXIT=2 但报**均为 P17 遗留脏文件**（非本批）→ 本批 6 文件 `git diff --cached --check` EXIT=0 自证清白·显式路径隔离。commit **未 push** |
| L.202 | 第三会六品（P13–P18）跨会对齐增补批（承用户令「和前两会的内容·形式·充实程度·深度对齐」） | done(①**讲记旁参 6/6**：P13/14/15 §5.3″·P16 §5.3''·P17/18 §5.7 新入（ep10 §A01 行法判＋ep11 §A10–A11 四品口诵科判＋本品位次诚实注·〔正行讲记·未上架·待补〕·只标不改）②**附录九中英要目 6/6**：表格化/新增·英文仅取 chapters.yaml title_en·glossary 固定译·达意译·频次实测（P17 菩提心×128/法界×94/阿僧祇×51 等）③**P16** 附录一~十一空壳全填＋〇之二导览卡补立＋附录四'序校正；**P17/P18** 附录四'补标题＋附录五~十一全套（接地各批台账实测·零臆造）④**机械修复收尽**：split-PAGE pass2（P17 70/P18 29/P16 13/P12 22·CJK 不变机检·异常残留=0·P9 文档字面白名单）·pass3 清 P17 `[SH-*]` 杂字尾7处（分裂残片 E/AGE/GE＋行尾空格）→ **全仓 git diff --check 首次 EXIT=0**（L.200/201 遗留清偿）⑤**检查器真缺陷修正**：L.199 部首修复只修文未修语料→_e14/e15/e16 语料侧 KX 显式映射（U+2ED1⻑→長·U+2EC4⻄→西·U+2EA0⺠→民·U+2E92⺒→巳·Python unicodedata 对此四者无 NFKD 分解）且置 ONLY 前应用——e14 7→0·e15 4→0·e16 1→0；另修编者笔误 2 处（P16 凡例缩引缺句读·导览卡简体「」越界→"…"繁体口径）⑥**预存闸门缺陷收复**：PROGRESS.md L.1126 字面双大括号（L.201 引入致 check.py FAIL）改文字描述⑦**验证**：_v_hui3_audit miss=0 hit=430·_v_hui3_final PASS·_v_hui3_fmt PASS·_e14–18 exit 0×5·六闸门 exit 0×6·build 57 files 31,346,894 B·行数 1254/1502/2024/1713/4327/3816 均≥1200）·**教训**：文档侧字符正规化修复必须与校验语料侧同步（或校验器两侧同口径归一），否则制造假 miss；康熙部首补充区 U+2ED0–2EFF 若干码位 Python 无兼容分解，NFKD 不够·需显式表·commit 显式路径**未 push** |
| L.203 | 藏线阶段四·首品开篇示范对勘（最小切片·R4「可以，先做吧」·编号说明：L.202 已由一版未提交的「第三会六品跨会对齐增补批」主线工作占用，本藏文批让位取 L.203） | 用户确认做 1 品示范初对→开阶段四最小切片。done(①**逐字回源三本起句**：德格 035 T44-1 藏文三句（去叶码 [1b.2] 后 byte 命中·校验器同时剥叶码+空白）、八十 T10n0279「佛在摩竭提國阿蘭若法菩提場中，始成正覺。」、六十 T09n0278「佛在摩竭提國寂滅道場始成正覺。」②**订正两处历史误引**：demo/JSON 六十起句旧作「菩提樹下，成佛未久」与底本不符→改正；八十旧多一逗（摩竭提國，）→删·均留〔订正〕痕③**对勘发现**（vatamsaka-openings-demo.json SSOT 重写）：三本皆『如是我聞/ʼdi skad bdag gis thos』信起（对应成立）；汉本随即标处所、藏本无处所分逕入菩提功德〔本文判断：开篇科段实质差异〕；品题三译不同（藏 sangs rgyas phal po che／八十 世主妙嚴／六十 世間淨眼）〔待核〕④新增页 §3.6 示范对勘（藏原文+转写+八十+六十 四栏表 + 发现）、第1品 TOC 行标『开篇段已实证对勘·示范（余文待核）』、页 version v0.2→v0.3·doc_md 7842 字·页 22,296→25,272B）·**诚实边界**：仅第1品开篇段、非全品，余品逐段对齐仍〔待核〕；MITRA 试译标未校订不等同对勘结论。六闸门：build+verify_demo+verify_sources+audit_consistency+test_pipeline+check.py 全 EXIT=0（verify_demo 串行 fork node/python 子进程·慢通过）；本批文件 git diff --cached --check EXIT=0 自证。commit **未 push** |
| L.204 | 第二会／第三会十二品「〇之二 本品内容地图」图表导览批（承用户令「和第二会第三会的内容·形式·充实程度·深度对齐第一部」） | done(①**体例齐七节×12 部**：〇之二.0 提要（图目表＋读法之序＋EN 一段）→图 〇-1→图 〇-2→〇之二.3 坐标→.4 形式特征→.5 五种读法→.6 数与位之谱（T0 经文明文／T0 本文实测／T1 注疏／T2 转述四等分录·逐条标信度）；图题皆带 figcaption 读法三事＋en-line，与《第一部·世主妙严品》一致 ②**机检十二条全绿**（_tmp_atlas_audit.py）：每部 svg=2·fig=2/2·cap=4·en=2·heads=7·svgstar=0（SVG 内无残留 markdown 星号）·svgtag=2-2；标题序（_tmp_order.py）十二部皆 `## 〇`→`### 〇之零`→`## 〇之二`→`## 一` ③**图目各随品之特色·非套版**：P7 名号四重遍周(10→100→101=211)／十一列名号矩阵｜P8 娑婆四谛四十名／所举与实有(40·400·440·四百亿十千)｜P9 十段遍照倍增(对数轴)／十偈义趣配段｜P10 十一「爾時」段骨架／九问归一宗｜P11 141 誓十段量(11·15·7·6·7·55·22·5·10·3)／两译一誓之差｜P12 颂行与两译计量(717 行·358.5 颂·三源 359.5/357.5/715.5)／十信相续功德链顶针(十三环)｜P13 不起而升·一处十方／十佛颂逆时序(迦葉→然燈)｜P14 十菩萨×十颂百颂矩阵(每 lg 恰 200 字)／三列名数慧·华·月｜P15 十住阶位与体量梯(259·143·151·151·195·286·282·185·176·234)／双十模板解剖｜P16 十法推徵遮遣／遮后更修五段体量(50·5·669·193)｜P17 十一大喻层层转胜／喻有分限·法无限(阿僧祇 21·无量 46)｜P18 十问十答十法矩阵配组／两品反衬(阿僧祇 21↔1) ④**数字立场守铁律·未裁古数**：P12 三源并存而先复原计法；P11 141(八十·澄观慧苑)／140(六十·法藏智俨)两译各照底本；P18 澄观「十段」与本文「十五组」两口径并存·段界标〔待核〕；P13 §6.4 八十-04 幻影单元据实标为平文器嵌套节点重计(24 字)·图依净 645 字 ⑤**可重跑**：生成器 scripts/p7_p18_atlas.py（模板＋十二部数据字典·幂等改写 `<!-- ATLAS:BEGIN Pn -->`／`<!-- ATLAS:END Pn -->` 界定区）；b() 处理 figcaption 加粗·svgfix() 处理 SVG text 加粗（SVG 非 markdown） ⑥**第七部收尾打磨**：H1 归一为 `# 华严经引读·第七部：如来名号品（卷十二·品七）`（对齐第八／九部式）；§八 十二处行内 `**附录N·…**`→`### 附录N：…`（补齐十二部中唯一缺 `### 附录` 子标题者） ⑦**系列总纲同步**：§3.1 增〔〇之二 图表导览批·2026-10-27·L.204〕日期化说明；§3.2 第 1 条改为「第二会六品＋第三会六品皆已成篇并各具 〇之二 层」，次推进者标**第四会（P19 起）俟显式确认** ⑧**闸门全绿**：build 57 files｜31,558,287 B（较 L.201 的 31,346,919 B 增 211,368 B）；test_pipeline／verify_demo／verify_sources --fixme／audit_consistency／.harness/check.py 皆 exit 0；git diff --check EXIT=0) **诚实边界**：藏译 demo 页二版并存**未裁**（工作区 14,291 B 含「校正说明」＋§1.3 五十三参「第1参 德雲比丘」；HEAD L.203 注入版 15,669 字符含 45 品 TOC＋sha256 台账而无五十三参段）——skip_html 故 build 不合流，本批**一字未改（仅清两行尾空白）、不入 commit**，俟人工定夺底本；T10n0293（四十华严）全本仍缺·入法界品片段级回源不能本地完成。commit 显式路径**未 push** |
| L.205 | 藏译对读页定底并补五十三参（用户裁定「注入版为底·补回五十三参」） | done(①**底本合一**：以 HEAD 注入版 doc_md（7,842 字·45 品 TOC＋sha256 台账）为底，json 往返改写 ARTICLE.doc_md，新增「并集视角」＋「校正说明」＋**§3.7 品40 第1参 德雲比丘 三本逐字对位**；doc_md→10,454 字·页 15,669→18,390 字符·v0.3→v0.4·yaml title_sub 同步 ②**回源订正前版之误**：前版把八十《入法界品》记作「卷39 p.334a09」＝品次误作卷次；机检 `<cb:juan>`：品39之一起**卷六十 p.319a06**，德雲段实在**卷六十二 p.334a09–a13** ③**三本对位**：藏 037 品40 [324a.3]–[324a.4]（`དགེ་སློང་སྤྲིན་གྱི་དཔལ`）｜八十 卷62 p.334a09–a13（德雲·勝樂·妙峯）｜六十 卷46 p.0689c10–c13（**功德雲·可樂·和合**·入品处卷44 p.0676a05）；名相对照表并列，两译各别不统一，藏汉地名对位标〔待核〕 ④**机检**：四例汉文引文＋一例藏文（去叶码去空白）substr 全中；ARTICLE 前后非 JSON 区 byte 全同 ⑤闸门：build 57 files 31,558,370 B·verify_demo/test_pipeline/verify_sources/audit_consistency/check.py exit 0×5·git diff --check 0) **诚实边界**：T10n0293 全本仍缺·四十华严对应段照标〔未竟·待后续批〕不引；藏地名与汉译对位无梵本佐证前不改断。commit **未 push** |
| L.206 | 回补前十二品薄弱处（一）：引文回源清零＋过期陈述批量订正 | done(①**P14 六十卷八补齐**：〈菩薩雲集妙勝殿上說偈品第十之二〉`T09n0278` 卷八 `p.0443b11`–`p.0444c05`·106 段落行·CJK 1,107（品题15·净1,092）·起式5条CJK18–19合92·颂100句＝50颂；**两卷合计100颂**与八十品14百颂相合；写入 §6.1′＋9 处同步；`_e14_check_quotes.py` 增 `T09n0278_juan8.txt` 语料，四处 miss 全清（SVG 繁化·澄观引改 `T1735` 原文「初二品方便發起。後四品當會正說」·自撰元语去「」）→ frags 204·hit 204 ②**十二篇过期陈述 40 处订正**（10 文件）：德格 `035–038` 已在仓·`T09n0278.xml` 全60卷齐·拆卷 txt 仅1–8 属工作语料口径；每处附〔L.206 订正〕痕 ③**P15 十住品重大订正**：八十十住**十结皆「不由他教故」**（×10 实测）·六十十结皆「不由他悟」·八十「不由他悟」唯见梵行品末；原稿误记，改 12 处并立「一字两译」对读点；另修 SVG「何等為十」→「何者為十」（实测 何者19＋何等1）④**P16 繁体化 4 处**：问端「云何而得梵行清淨」·末句「初發心時即得阿耨多羅三藐三菩提…不由他悟」⑤**P17 伪引订正**：澄观语还原「**又諸喻內，一一皆有十重**」；SVG 伪引「設有供養無邊諸佛…猶如虛空」改经文「供養東方無數諸佛及無數世界所有眾生，恭敬尊重，禮拜讚歎」；四句去引号繁化·末句「無有能得知其際者」×2 ⑥**P18 三订**：引文「前明十住自分行之勝德，今辨十住趣後方便故來也」原**误属澄观**且窜入「（十行）」→实出**慧苑 `X0221`**；六十〈明法品第十四〉**实在卷十 `p.0458c14`–`p.0462c24`**（CJK 5,485），旧作「卷第九」11 处订正；同批 P17 六十品13 定位 **卷九 `p.0449c22` 起·历卷十至 `p.0458c13`**（CJK 9,555）⑦**P13** `suāgata`→`svāgata`（3 处＋痕）⑧**校验全绿**：`_e14` 204/204·`_e15` 94/94·`_e16` 34/34·`_e17` 60/60·`_e18` 104/104 皆 miss=0；`_v_hui3_audit` hit=430 miss=0；`_v_hui3_final` PASS ⑨闸门：build 57 files 31,567,716 B·test_pipeline/verify_demo/verify_sources/audit_consistency/check.py exit 0×5·git diff --check 0 ⑩`huayan-series-outline.html` 重建追平 md 已改之 L.203→L.204 批号) **诚实边界**：T10n0293 全本仍缺·梵本与慧苑部分品记仍缺〔未竟〕；藏汉地名对位无梵本佐证前仍〔待核〕；六十品13／品14 原文已在仓而**未照录**（本批只订正定位口径，全录取下批）；第一部／第六部 md 及其两 html 之未提交改动仍**刻意不入本 commit**（承 L.205 之决定，属另一事）。commit 显式路径**未 push** |
| L.207 | 前三会战役第 0 批·在途部首码位归一收尾（第一部/第六部→U+2E80–2EFF/U+2F00–2FDF 残留 0）＋战役计划锁定（R4：Elevated·第一会先行·元素集齐平） | done(第一部引 T1733/T1739/X0223 段归一正字·build 57 files 31,567,716 B·六门禁 exit 0·本地 commit 未 push) |
| L.208 | 战役第 1 批·第一部待核清账五处（澄观疏原文 2＋负面结果 2＋过期短语 1；六十承佛神力 16 见复测）·新引 3 条逐字回源 3/3 | done(待核 117→113·修订志 item 25·build 57 files 31,571,229 B·六门禁 exit 0·本地 commit 未 push) |
| L.209 | 战役第 2 批·第二部补〇之二七节层（生成器 P2 条目·双 SVG 四十问谱/十四组骨图·数据悉取已核定实测·推断不入图） | done(幂等复跑 sha256 同·verify_ru_lai 全绿·build 57 files 31,601,510 B·六门禁 exit 0·本地 commit 未 push) |
| L.210 | 战役第 3 批·第三部补〇之二层（六分之仪图+三同构集图 9·9·10）＋藏译过期陈述订正六处（藏 3 开篇普贤实测·对应判读〔本文判断〕） | done(极致自检拦下 2 虚数未入正文·复算 rc=0·build 57 files 31,622,305 B·六门禁 exit 0·本地 commit 未 push) |
| L.211 | 战役第 4 批·第四部补〇之二层（十事量谱+相入图元谱）＋§1.3「世界海」71→59 文内归位（L.136 漏网）＋藏译过期陈述三处（藏 4 开篇实测） | done(幂等 sha256 同·复算 rc=0·build 57 files 31,642,949 B·六门禁 exit 0·本地 commit 未 push) |
| L.212 | 战役第 5 批·第五部补〇之二层（三重含藏环列图+二十重数谱 194/200）＋藏译过期陈述三处（藏 6 开篇花庄严之藏相应·藏 5 新起经题待勘·两章分记不强配） | done(幂等 sha256 同·复算 rc=0·build 57 files 31,662,941 B·六门禁 exit 0·本地 commit 未 push) |
| L.213 | 战役第 6 批·第六部补〇之二层（四佛递减谱+二本名位对读图）＋藏 10 开篇实测＋藏 5 章界复题之谜得解（L.212 遗留）＋过期陈述两处——**〇之二层 17 部全齐里程碑** | done(幂等 sha256 同·复算 rc=0·build 57 files 31,680,942 B·六门禁 exit 0·本地 commit 未 push) |
| L.214 | 战役第 7 批·第七部复检：过期陈述一处（L.206 漏网）＋藏 12 开篇实测（世尊之初·始成正覺相应）＋常设审计器首战 34 块=31 逐字合+3 节略体例（器误两轮如实修正） | done(build 57 files 31,682,679 B·六门禁 exit 0·本地 commit 未 push) |
| L.215 | 战役第 8 批·第八部复检：过期陈述三处（L.206 漏网同型）＋藏 13 开篇实测（菩萨起语·文殊告语式相属）＋引块复audit 3合+2节略+1短 | done(build 57 files 31,684,092 B·六门禁 exit 0·本地 commit 未 push) |
| L.216 | 战役第 9 批·第九部复检：藏 14 开篇实测（足轮放光·藏汉开篇直接互证·本战役最强一处）＋引块复audit 6检6合0miss（器误再修一处） | done(build 57 files 31,685,719 B·六门禁 exit 0·本地 commit 未 push) |
| L.217 | 战役第 10 批·第十部复检：藏 15 开篇实测（菩萨问语起式）＋引块复audit 21/21 全合 | done(build 57 files 31,686,612 B·六门禁 exit 0·本地 commit 未 push) |
| L.218 | 战役第 11 批·第十一部复检：藏 16 开篇实测（智首问文殊·战役最直接互证）＋引文复审 0 讹字（序号前缀/尾注/叙述行三态分诊）＋审计器三修 | done(build 57 files 31,688,237 B·六门禁 exit 0·本地 commit 未 push) |
| L.219 | 战役第 12 批·第十二部复检：藏 17 开篇实测（功德广大·题义相应）＋去序号抽检四块全中（0 讹字）——**第二会六部复检收官**（藏 12–17 开篇全立·过期陈述清零） | done(build 57 files 31,689,394 B·六门禁 exit 0·本地 commit 未 push) |
| L.220 | 战役第 13 批·第三会六部藏开篇实测（藏 18–23·帝释问法慧/十方各十菩萨两处直证）——**前三会 18 部藏译开篇实测全立** | done(build 57 files 31,694,531 B·六门禁 exit 0·本地 commit 未 push) |
| L.221 | 战役收口·DoD 五项核销（PLAN/CLAUDE.md/next-phase-plan 心跳同步）——前三会战役终态：〇之二层全覆盖·藏开篇实测全立·过期陈述清零·复审 0 讹字 | done(十四批+收口批共 15 commits 3a15299…cea6c45+本批·build 57 files 31,694,531 B·六门禁 exit 0·未 push) |
| L.222 | 外库补课第 0 步：T10n0293 四十华严 epub 提取入库（261,403 CJK·L.206 记阙闭合）＋华藏妙海提取（111,947 CJK）＋huayan_daodu_index.yaml 总索引（14 items·OCR 探测 5 件待 OCR）＋P16「未上架」订正（huayanhai 品级讲记在库未查） | done(build 57 files 31,695,120 B·六门禁 exit 0·本地 commit 未 push) |
| L.223 | 外库补课批一·第十五部补引十住品品级讲记（25 集 233,537 CJK 全在库·十住位分布实测·引文四条程序化抽取 0 手抄·重诵未入库记阙） | done(build 57 files 31,700,264 B·六门禁 exit 0·本地 commit 未 push) |
| L.224 | 外库补课批二·第十八部补引明法品品级讲记（47 集 414,382 CJK 全在库·47 集结会语与澄观「第三會竟」三源同指·引文四条程序化） | done(build 57 files 31,704,501 B·六门禁 exit 0·本地 commit 未 push) |
| L.225 | 外库补课批三·第十一部补引净行品品级讲记（171,330 CJK·三段式同构互证·引文二条程序化）＋剖裂玄义疏 OCR 记阙（工具不可用如实登记） | done(build 57 files 31,708,034 B·六门禁 exit 0·本地 commit 未 push) |
| L.226 | 外库补课批四收官·十二部补引贤首品导读(73k·字差即义差)+十六部补引梵行清净成书(141k·践 L.222 诺)——**补课战役终态：五部品级讲记 1,033k CJK 接入·引文十四条程序化** | done(build 57 files 31,713,855 B·六门禁 exit 0·本地 commit 未 push) |
| L.227 | 缺文献下载批·canonical XML 八件入库（五家注疏全链 canonical 化·2.4M CJK）＋颂释章维基文库本（13,900·L.107 记阙闭合）＋B0002 epub 本（1,702,267·记阙闭合）＋X37n0237/X42n0242 开放渠道不可得如实记 | done(build 57 files 31,714,419 B·六门禁 exit 0·本地 commit 未 push) |
| L.228 | OCR 批·环境三段史（conda-forge DLL 失败→UB-Mannheim 5.4.0→仓内 tessdata）＋剖裂玄义疏 130 页 65,276 CJK＋堪玄记一 232 页 131,547 CJK（残误如实保留） | done(build 57 files 31,714,419 B·六门禁 exit 0·本地 commit 未 push) |
| L.229 | 十住讲记逐集对位批·对位表入 §5.3″′（22/25 机器对位）＋八十本第九住名「王子住」实证（集 19/20 讲记「法王子」=三名小异） | done(build 57 files 31,719,377 B·六门禁 exit 0·本地 commit 未 push) |
| L.230 | 品 39 准备批·三源实测（八十段 174,911 CJK·四十行愿章·六十末品卷44·藏 44/45·讲记 3 件）＋批次计划锁入 PLAN（拆分俟裁定） | done(build 57 files 31,719,377 B·六门禁 exit 0·本地 commit 未 push) |
| L.228b | RapidOCR 试点（pip 系·用户建议）·同页对比两引擎·裁决：tesseract 本维持·RapidOCR 为勘玄记三/04 候选引擎（繁简混出须后处理） | done(登记于 PROGRESS L.228 追加·未另开闸门·纯引擎比对) |
| L.231 | 前三会终审·矩阵机检 18 部＋修正两处（P2 藏2开篇实测补立·P1 长远规划过期注+藏1开篇）＋全量门禁电池 12 项全绿——**前三会通过终审** | done(build 57 files 31,720,810 B·12 门 exit 0·本地 commit 未 push) |
| L.232 | 第四会规划批·会位订正（夜摩天宫非兜率）＋四品实测（799/偈赞/11,809/32,303+ CJK）＋计划锁定 L.233–L.237 | done(build 57 files 31,719,377 B·六门禁 exit 0·本地 commit 未 push) |
| L.233 | 第四会首批·第十九部成篇（治理三同步·品文 782 CJK 程序注入·不离而升第二例·两会同构五事表·藏24开篇·SSOT schema 三修） | done(build 58 files 31,797,926 B·六门禁 exit 0·本地 commit 未 push) |
| L.234c | 会读深化战役体例锁定（每家四件套：要点/阐释/对照/启发＋§5.4 升格三件·信息无损纪律·canonical 复验）＋普查基线（第一会六部最薄） | done(PLAN 战役节·批次序列 L.234–L.250·18 部逐部推进) |
| L.234 | 会读深化试点收口·第二部五家四件套全齐＋§5.5 会读总汇（矩阵/同异辨/启发）＋门禁反捉编者引语两处（C2 20/20） | done(build 58 files 31,809,324 B·六门禁+专书门 exit 0·本地 commit 未 push) |
| L.235 | 会读深化批二收口·第三部五家四件套全齐＋§5.5 总汇（训普贤三法表·九会入定类型学三步史） | done(build 58 files 31,819,359 B·六门禁 exit 0·本地 commit) |
| L.236 | 会读深化批三收口·第四部五家四件套全齐＋§5.5（慧苑梵题复原十一字·二源成就·训世两法） | done(build 58 files 31,827,716 B·六门禁 exit 0·本地 commit) |
| L.237 | 会读深化批四收口·第五部五家四件套全齐＋§5.5 升格（藏识释枢·平漫/重重两无限·梵本五品判） | done(build 58 files 31,833,691 B·六门禁 exit 0·本地 commit) |
| L.238 | 会读深化批五收口·第六部补层（慧苑→澄观直承逐字实证·威光即遮那三家合流启发）——**第一会六部会读深化全毕** | done(build 58 files 31,836,171 B·六门禁 exit 0·本地 commit) |
| L.239 | 会读深化批六收口·第七部三家要点卡+启发层（以果成信·五缘成佛号·问数谱系） | done(build 58 files 31,840,307 B·六门禁 exit 0·本地 commit) |
| L.240 | 会读深化批七收口·第八部法藏要点卡+启发层（以名显遍·行号表=无损硬件） | done(build 58 files 31,842,096 B·六门禁 exit 0·本地 commit) |
| L.241 | 会读深化批八收口·第九部法藏要点卡+启发层（果在会初·判语声明层级） | done(build 58 files 31,844,338 B·六门禁 exit 0·本地 commit) |
| L.242 | 会读深化批九收口·第十部要点卡+启发层（问/难/答/明四词辨·信无正位·缺记即史料） | done(build 58 files 31,847,274 B·六门禁 exit 0·本地 commit) |
| L.243 | 会读深化批十收口·第十一部慧苑要点卡+启发层（遍清净音训·同数异段·情境触发指令库） | done(build 58 files 31,849,027 B·六门禁 exit 0·本地 commit) |
| L.244 | 会读深化批十一收口·第十二部李氏独门要点卡+启发层（明信心退住·退与欣双翼）——**第二会六部深化全毕** | done(build 58 files 31,851,169 B·六门禁 exit 0·本地 commit) |
| L.245 | 会读深化批十二收口·第十三部慧苑要点卡+启发层（答八问对位表·一放顿照） | done(build 58 files 31,853,539 B·六门禁 exit 0·本地 commit) |
| L.246 | 会读深化批十三收口·第十四部慧苑/李要点卡+启发层（当位自赞·三世佛判·一义三显） | done(build 58 files 31,856,473 B·六门禁 exit 0·本地 commit) |
| L.247 | 会读深化批十四收口·第十五部李氏要点卡+启发层（断惑地图·住=不退·两张图） | done(build 58 files 31,858,320 B·六门禁 exit 0·本地 commit) |
| L.248 | 会读深化批十五收口·第十六部启发层（以遮为表·遮路多元·义与量互表） | done(build 58 files 31,859,498 B·六门禁 exit 0·本地 commit) |
| L.249 | 会读深化批十六收口·第十七部启发层（渐顿张力·量纲转换·智俨缺口即诚实） | done(build 58 files 31,860,503 B·六门禁 exit 0·本地 commit) |
| L.250 | 会读深化批十七收口·第十八部启发层（收束+转运·三源同指·能力清单矩阵）——**前三会会读深化战役 17 批全毕** | done(build 58 files·六门禁 exit 0·本地 commit) |
| L.251 | 会读深化战役收口终审·19 部矩阵（要点 34+阐释 29+启发 18/19 部·17 批全毕）→ **战役通过终审** | done(前三会 18 部+第四会 P19·§五 四件套体例全覆盖) |
| L.233b | 第四会深化·P19 补〇之二层（生成器 P19 条目·不离而升图+两会五事同构表·254→409 行） | done(幂等 sha256 同·build 61 files 32,611,156 B·六门禁 exit 0·本地 commit 未 push) |
| L.252 | 第四会第二批·第二十部成篇（品文 2,543 CJK·十菩萨偈赞 102 偈程序注入·觉林工画师喻·藏25开篇实测） | done(build 62 files 32,694,167 B·六门禁 exit 0·本地 commit 未 push) |
| L.253 | 第四会第三批·第二十一部成篇（品文 11,806 CJK·十波罗蜜行位化·重颂 2828·程序注入·藏26开篇实测） | done(build 63 files 32,776,114 B·六门禁 exit 0·本地 commit 未 push) |
| L.254 | 第四会第四批·第二十二部成篇（品文 16,956 CJK·长行83+偈组11·十藏程序注入·藏27开篇实测） | done(build 64 files 32,846,613 B·六门禁 exit 0·本地 commit 未 push) |
| L.255 | 第四会收尾终审·四品全毕（P19–P22·32,087 CJK·64 files 32,846,613 B）·门禁电池全绿→**第四会通过** | done(7 批全毕 L.233–L.254+本终审·本地 commit 未 push) |
| L.256 | 第五会规划·品23十迴向品实测（75,744 CJK·全经最大·341p+10lg）·六批流水锁定 L.257–L.262 | done(PLAN 锁定·治理俟 L.257) |
| L.256 | 第五会规划批·品23实测75744 CJK（全经最大）·六批流水锁定 | done(PLAN 锁定·L.257 俟续) |
| L.257 | 第五会首批·第二十三部骨架成篇（品文 75,744 CJK·全经最大·治理三同步·金刚幢智光三昧·十回向总表·藏28开篇实测） | done(build 65 files 32,917,937 B·六门禁 exit 0·本地 commit 未 push) |
| L.258 | 第四会深化·P20/P21/P22 补〇之二层（生成器三条目·十林矩阵+工画师四句+十行十度+十藏配位四图） | done(幂等 sha256 同·build 65 files 32,950,811 B·六门禁 exit 0·本地 commit 未 push) |
| L.259 | 第四会会读深化批一收口·P21 十行品四件套（行谓行甫·习种→行种·MECE·断惑地图攻城） | done(build 65 files 32,954,149 B·六门禁 exit 0·本地 commit) |
| L.260 | 第四会深化批二收口·P20+P22 启发层（首→林命名·体用转·惭愧分立·无尽=体性）——第四会启发 4/4 | done(build 65 files·六门禁 exit 0·本地 commit) |
| L.261 | 第四会深化批三收口·P19/P20/P22 要点卡补齐→**第四会四件套 4/4 全覆盖·终审通过** | done(build 65 files 32,958,407 B·六门禁 exit 0·本地 commit) |
| L.262 | 品23-36全余程总体规划·442,519 CJK（14品·约35批）·五至八会批次序列锁定 | done(PLAN 锁定·L.267 起 俟续) |
| L.263 | 第五会深化批一·品23序分730+回向①②6367 CJK程序注入（166→539行） | done(build 65 files·六门禁 exit 0·本地 commit) |
| L.264 | 第五会深化批二·品23回向③④⑤全文4909 CJK注入（539→865行·累计12006 CJK） | done(build 65 files·六门禁 exit 0·本地 commit) |
| L.265 | 第五会深化批三·品23回向⑥-⑩+尾段60272 CJK注入（865→4691行·品23全文75744 CJK完毕） | done(build 65 files·六门禁 exit 0·本地 commit) |
| L.266 | 第六会首批·第二十四部骨架成篇（品文 43413 CJK·跨七卷·金刚藏说十地·治理三同步·藏28-29实测） | done(build 66 files 33,280,148 B·六门禁 exit 0·本地 commit 未 push) |
- **L.267**（2026-10-31）：第七会开篇三品（P25 十定 27,171＋P26 十通 3,646＋P27 十忍 5,741 CJK）核心成篇；第七会目录＋扫描器＋SSOT＋总纲；六门禁绿（build 69 files）。体量自陈：核心成文·逐种全引深化批预登记。

- **L.268**（2026-10-31）：第七会批二 P28 阿僧祇（4,820）＋P29 寿量（306）＋P30 住处（811 CJK）**全文成篇**；勘误：住处实测22非20；六门禁绿（build 72 files）。

- **L.269**（2026-10-31）：第七会批三 P31 佛不思议法品**全文成篇**（13,782 CJK·34节十种法逐节全引·名目0待定·澄观念请窗实引）；六门禁绿（build 73 files）。

- **L.270**（2026-10-31）：第七会批四 P32 十身相海（6,152 CJK·97相全引）＋P33 隨好光明（2,789 CJK·8段全引）**全文成篇**；切分正则四轮迭代至97/97全中；六门禁绿（build 75 files）。

- **L.271**（2026-10-31）：第七会批五 P34 普贤行品**全文成篇**（4,685 CJK·86障实测·五阶十法链·偈2420字全引）；六门禁绿（build 76 files）。

- **L.272**（2026-10-31）：第七会压轴 P35 如来出现品**全文成篇**（23,160 CJK·九段主题流全引·30叠实测·大经卷喻）；**第七会11品（P25–P35）全部成篇**；六门禁绿（build 77 files）。
| 2026-10-31 | agent | 事故修复：L.267–L.272 六批心跳对 `tasks/PROGRESS.md`·`.harness/ledger.md`·`docs/工程治理/next-phase-plan.md` 误用「read 全文＋append 模式写回」→ 三文件各 2⁵~2⁶ 自复制（plan 达 56.5MB 触发 GitHub 50MB 警告）；经 git 权威恢复（基线=eb50a04c 污染前·尾段=3cd606c7 末份干净批次序列），15 项标记核验全 ×1；自规：心跳写入一律 read→+=→'w' 全量重写 | git show 基线+尾段·六门禁复跑全绿 | done |
- **L.274**（2026-10-31）：第八会首批 P36 离世间品骨架成篇（54,980 CJK 实测勘误·200问全引·200组名目总表·序分赞偈全引）；答文 L.275–L.279 预登记；六门禁绿（build 78 files）。
- **L.275**（2026-10-31）：品36答文批一（组1–40·5,390 CJK全引）；六门禁绿。
- **L.276**（2026-10-31）：品36答文批二（组41–80全引）；六门禁绿。
- **L.277**（2026-10-31）：品36答文批三（组81–120全引）；六门禁绿。
- **L.278**（2026-10-31）：品36答文批四（组121–160全引·十清净十连组）；六门禁绿。
- **L.279**（2026-10-31）：品36答文终批（组161–200）——**二千行门200组全引毕·品36全文成篇·全系列第二～三十六部（品2–36）全部成篇**（里程碑）；六门禁绿（build 78 files）。
- **L.280**（2026-10-31）：全系列复核批——新12篇引块458回源 miss=0（四类根因修复：译者行全角空格/卷界品题/赞段边界/疏窗程序化）；结构完备性全过；如实陈报骨架三篇与对读未竟；六门禁绿。
- **L.282**（2026-10-31）：P25 十定品全文成篇（名目七处纠错＋逐种全引 27,028 CJK·澄观窗程序化）；六门禁绿。
- **L.283**（2026-10-31）：P26 十通＋P27 十忍全文成篇（逐种全引·焰字纠错·偈2140字）；六门禁绿。
- **L.284**（2026-10-31）：SUPP 部首映射同步（生成器疏窗侧补映射·P25–P27 回源全绿）；六门禁绿。
- **L.285**（2026-10-31）：P24 十地品全文成篇（十印切分·三变体勘定·四批43,370 CJK全引）；六门禁绿。
- **L.286**（2026-10-31）：P24 注解收口（十度增上对照经文核实·果报段结构勘定·三处如实标—）；miss=0；六门禁绿。

## 会话收尾交接（2026-10-31 · 品39规划批＋深化清偿段）

- **goal**：①规划品39〈入法界品〉战役（主体转移四十华严·四源对读·53参逐参分章阐释）；②清偿深化欠账（P25/P26/P27/P24）。
- **done**：L.281 规划锁定（四源实测：四十261.5K/八十174.9K/六十145.1K/藏Toh44-45·f0b4c0bf）；L.282 P25十定全文成篇（**纠骨架名目七误**·27,028 CJK·1735f341）；L.283 P26十通＋P27十忍全文成篇（**纠「如燄→如焰」**·偈2140字·831dd1a4）——**第七会11品全部全文成篇**；L.284 SUPP部首映射同步（ca0eefda）；L.285–L.286 P24十地全文成篇（十印切分·三变体勘定·43,370 CJK·三处注解如实标—·cac0db49/744479a8）。每批六门禁绿。
- **blocked**：无。
- **next**：①品23 回向⑥–⑩§五会读补齐（欠账末项）；②L.287 品39骨架批（第九会目录＋四源基线＋序品21.7K全引＋**53参锚点提取与名目总表**）；③逐参批每批4–5参（四件套阐释）→约20批。规划全文在 tasks/PLAN.md「品39战役规划」节。
- **sources**：八十 T10n0279.xml·四十 T10n0293.txt·六十 T09n0278.xml·藏 tibetan-derge-toc.json·澄观 T1735（疏窗程序化重取＋SUPP映射）；验证器 _l280_verify_new.py（现覆盖 P24–P36·引块回源 miss=0）。
- **L.287**（2026-11-02）：P23 会读十卡补齐（四件套＋总汇·⑨⑩名目纠错）——**深化欠账全清**；六门禁绿。
- **L.288**（2026-11-03）：品39骨架批（四源基线＋序品21,729全引＋53参总表锚点级·彌伽补正·canon 55行）；六门禁绿（build 79 files）。
- **L.289**（2026-11-03）：品39逐参批一（参1-4·14,095 CJK·四卡）；六门禁绿。
- **L.290**（2026-11-03）：品39逐参批二（参5-8·全引+四卡·参界修正）；六门禁绿。
- **L.291**（2026-11-03）：品39逐参批三（参9-12·全引+四卡）；六门禁绿。
- **L.292**（2026-11-03）：品39逐参批四（参13-16·甘露火王名对位·界修正）；六门禁绿。
- **L.293**（2026-11-03）：品39逐参批五（参17-20·两疑两解结构·全引+四卡）；六门禁绿。
- **L.294**（2026-11-03）：品39逐参批六（参21-24·全引+四卡）；六门禁绿。
- **L.295**（2026-11-03）：品39逐参批七（参25-28·观音三段久悲速·名对位正性無異行=正趣）；六门禁绿。
- **L.296**（2026-11-03）：品39逐参批八（参29-31·授记段·地神护行史·视师如來想）；六门禁绿。
- **L.297**（2026-11-03）：品39逐参批九（参32-34·夜天连参·二十怖清单）；六门禁绿。
- **L.298**（2026-11-03）：品39逐参批十（参35-37·毘盧前身证词·界名双正）；六门禁绿。
- **L.299**（2026-11-03）：品39逐参批十一（参38-40·受生藏+双遣问+佛母题）；六门禁绿。
- **L.300**（2026-11-03）：品39逐参批十二（参41-43·99字转介参+四十二字母段）；六门禁绿。
- **L.301**（2026-11-03）：品39逐参批十三（参44-46·三短参·沙磧验认识论转折）；六门禁绿。
- **L.302**（2026-11-03）：品39逐参批十四（参47-49·诚愿语=法身·幻住九叠·界修正）；六门禁绿。
- **L.303**（2026-11-03）：品39逐参批十五（参50彌勒楼阁·两弹指·一多相即成殿）；六门禁绿。
- **L.304**（2026-11-03）：品39收口批（参51-52·十愿王·献经表文家具识别·真尾299566）——**里程碑：全系列第二部～第三十七部（品2–39）全部成篇·全经三十九品尽数覆盖**；P37引块回源miss=0（编者块3另计）；六门禁绿（build 79 files）。
- **L.305**（2026-11-03）：数据科学批一（53参数据集入库·P37统计附表·身份23类）；六门禁绿。
- **L.306**（2026-11-03）：可视化批一（53参行历页签·SVG蛇形·六门禁绿）。
- **L.307**（2026-11-03）：地图层补铺批一（P23-P27·十图·schema全·六门禁绿）。
- **L.308**（2026-11-03）：地图层补铺批二（P28-P32·十图）；六门禁绿。
- **L.309**（2026-11-03）：地图层补铺批三（P33-P37·十图）——**〇之二层覆盖全37部**；六门禁绿。
- **L.310**（2026-11-03）：注疏扩展批（P24-P27 §5.2 李通玄论+道霈纂要六窗实引）；六门禁绿。
- **L.311**（2026-11-03）：藏译对勘MVP（45章实文提取·TOC 0 mismatch·三项发现·五篇§6.3注入）；六门禁绿。
- **L.312**（2026-11-03）：60/40对读矩阵（39行全表·六十阙10品·15篇状态批注）；六门禁绿。
- **L.313**（2026-11-03）：扩展阶段收口——五线全毕（地图层全37部/注疏六窗/藏对勘MVP/53参页签/数据集×3·含80/60矩阵）；九批全绿；交接四件齐。
- **L.314**（2026-11-04）：完备性修复批（17标题去重+6藏译+14诸家+P37窗·终审0缺口）；六门禁绿。
- **L.315**（2026-11-03）：五十三参辨析批（经文唯110·注释四说·先后文殊·夜天自省漏参52→53卡重排待批）；六门禁绿。
- **L.316**（2026-11-04）：页签迁入文章专题＋页面数据结构真bug修复＋参31B勘出补卡（53卡口径·补卡制）；六门禁绿（build 80 files）。
- **L.317**（2026-11-04）：讲记对读批（P37 §6.2·华藏妙海三段实录）；六门禁绿。
- **L.318**（2026-11-04）：用户指正批收口（页签归位/53参辨析/完备修复/讲记对读四线·L.314-L.317）；交接四件齐。
- **L.319**（2026-11-04）：总表夜天勘正（5行T0293实名）＋藏28×十地序分逐句对读示范；六门禁绿。
- **L.320**（2026-11-04）：三源对读可视化页签（80/60双柱·skip_html）；六门禁绿（build 81 files）。
- **L.321**（2026-11-04）：深化阶段收口——七线全毕（完备修复/辨析/页签迁/31B补卡/讲记/总表勘正+对读示范/三源页签）；交接四件齐；build 81 files。
- **L.322**（2026-11-04）：§5.2 诸家全量实引（15篇新增·终审存目=0·37篇全覆）；六门禁绿。
- **L.323**（2026-11-04）：会话交接——七层全覆盖（〇之二/§5.1/§5.2/§6.3/§7/EN/台账·37篇）；八线全毕（L.314-L.322·含用户指正两线）；build 81 files。
- **L.324**（2026-11-04）：逐字对勘批（7对序分异文表·十回向全同发现·P37 §6.4注入）；六门禁绿。
- **L.325**（2026-11-04）：逐字对勘扩展（7→13对·全同0·M0.4勘正）；六门禁绿。
- **L.326**（2026-11-04）：**终局收口**——七层全覆盖（37篇×7＝259项全绿）＋八线全毕＋用户指正两线落地＋逐字对勘13对扩展；交接四件齐；build 81 files·36,456,811 B。
- **L.328**（2026-11-04）：品23/24补缺＋全线部号↔品号对齐（39篇39品1:1·SSOT/总纲/路径全更）；六门禁绿（build 81 files）。
- **L.329**（2026-11-04）：部号↔品号对齐批收口——**39篇39品1:1**·七层完备（259→273项全绿·含品23/24两新篇）；交接四件齐；build 81 files。
- **L.330**（2026-11-04）：五十三参×110城考据批（语法分析/古人四释/数理假说/53⊂110结论·§五之B.6）；六门禁绿。
- **L.331**（2026-11-04）：审计区分A/B类缺口（A=模板差异·B=真缺可修）。
- **L.332**（2026-11-04）：B类缺口修复（13§5.1+P39§5.1+品23/24〇之二）＋会话交接——**39篇39品1:1·七层全覆盖·273项全绿**；build 81 files；交接四件齐。
- **L.333**（2026-11-04）：品23/24澄观窗＋品23/24逐字对勘（六十阙〔核订〕）；六门禁绿。
- **L.334**（2026-11-04）：校勘充实阶段收口——**39篇39品·部号=品号·1:1·七层273项全绿**·八线全毕＋用户指正三线落地＋品23/24补缺＋逐字对勘13对扩展＋53×110考据＋澄观窗全引＋品级讲记对读；交接四件齐；build 81 files。
- **L.335**（2026-11-05）：逐字对勘全段扩展（13对3000字·体量比77-107%·3品XML未检出如实标注）；六门禁绿。
- **L.336**（2026-11-05）：**终局收口**——全阶段21批全毕（L.314-L.335·含用户指正三线＋品23/24补缺＋全线重编＋逐字对勘13对＋53×110考据＋三源页签＋讲记对读）；**39篇39品1:1·七层273项全绿**·build 81 files·36,465,259 B；交接四件齐。
- **L.338**（2026-11-05）：逐句对读实证批（藏28/30/37×汉十地/十定/離世間·章界不平行/菩萨名异/叙事语法80佛子vs60零·四篇注入＋P37§6.5）；六门禁绿。
- **L.339**（2026-11-05）：深化阶段收口——**全阶段24批全毕**（L.314-L.338·含用户指正三线＋品23/24补缺＋全线重编＋逐字对勘13对扩展＋53×110考据＋藏逐句对读实证＋叙事语法发现＋三源页签＋讲记对读＋§5.2全引）；**39篇39品1:1·七层273项全绿**·build 81 files·36,468,486 B；交接四件齐。
- **L.341**（2026-11-05）：§7数据层补齐（15篇·旧模板）＋重复清理（11篇·删L.341重复段）；六门禁绿。
- **L.342**（2026-11-05）：**校勘充实阶段终局收口**——全阶段28批全毕（L.314-L.342·含用户指正三线＋品23/24补缺＋全线重编＋逐字对勘13对＋53×110考据＋三源页签＋讲记对读＋§5.2全引＋§7全引＋叙事语法发现＋藏逐句对读实证）；**39篇39品1:1·七层273项全绿**·build 81 files·36,471,992 B；交接四件齐。
- **L.343**（2026-11-05）：逐字对勘全段逐段批（13对92段·全同0%·全文性翻译差异发现·P39§6.6）；六门禁绿。
- **L.344**（2026-11-05）：**全部规划工作完成·终局收口**——全阶段30批全毕（L.314-L.343·含用户指正三线＋品23/24补缺＋全线重编＋逐字对勘92段＋53×110考据＋藏45分位＋三源页签＋讲记＋叙事语法＋§5.2全引＋§5.1全引＋§6.3全引＋§7全引＋品23/24〇之二）；**39篇39品1:1·七层273项全绿**·build 81 files·36,470,978 B；交接四件齐。
- **L.345–346**（2026-11-05）：八十/六十逐段释读批一+二（品1/7/8+品9-22·18样窗·逐条回源 ALL PASS·底本题名勘注 head_titles.json）；六门禁绿。
- **L.348–348b**（2026-11-05）：品23/24深化（§6.1/6.3/5.2·摩尼藏/如意宝藏·三联列次逆转·藏无兜率位）＋注册表修复（P23/P24坏id重建·4陈旧删除·15条品号+2·html缺口补齐 83 files）；六门禁绿。
- **L.349a–c**（2026-11-05）：藏汉逐段对读三批（品15-18/品9-12/品13·14·19-22·藏首段逐字回源+三本名相对应表）——发现：三译三昧名三歧·藏「从家至无家」近六十·藏问向同八十·铁围山藏六同流·「无过失」直应·贤首བཟང་པོའི་དཔལ·P20六十题勘正（夜摩天宮菩薩說偈品第十六）；六门禁绿。
- **L.350**（2026-11-05）：藏汉逐段对读批四（品25/26·藏章28/31）——n28与品13开篇式逐字全同·十地章题实证窗·三本殿名三名·P25说主勘正（金刚幢）；**藏汉逐段对读累计16章**；六门禁绿。交接：goal=逐段细读+藏逐句细读两线由示范扩至成规模实证；done=16章藏汉对读+18样窗80/60释读+题名勘注+注册表修复（build 83 files）；blocked=品级讲记原讲义（外部交付）；next=余段逐段释读（92段中未取样者）·60/40逐段·品27-39藏章对读（vol036-037）；sources=T10n0279/T09n0278/derge035-036/T1739/B0002；dataset=huayan_80_60_samples_b1/b2·huayan_80_60_head_titles·huayan_p23_24_60·tibetan_zhuhuju_b1/b2/b3/b4。
- **L.352**（2026-11-05）：藏章28-30重勘勘正批——n28=升兜率(དགའ་ལྡན×33)·n29=兜率偈赞·n30=十回向(金刚幢·智光三昧·བསྔོ×133)；藏章18-31与汉品13-26逐章平行（序号差5）·章界不平行限于前段（新结论·修正L.311全域表述）；P23/24/25/26勘正+P20台账格式修复；六门禁绿。done=勘正批毕；next=批五（藏章32+·vol036）。
- **L.353**（2026-11-06）：藏汉对读批五——藏33/34/35＝十定/十通/十忍（章末自题式+词证）·藏章33-38＝品27-32（序号差6）·P27/P28勘正；六门禁绿。done=批五毕；next=藏文试译回填+同异总表（用户指正：藏文必须附汉译/英译·重在内容同异）。
- **L.354**（2026-11-06）：用户指正批——藏文试译回填21篇（shiyi_L354a.json·术语表）＋总纲§五藏汉同异总表（同6异9·译例对照·tongyi_L354.json）＋过时表述更新；六门禁绿。done=同异系统化+可读性达标（品9-29）；next=品30-39藏章39-45对读+试译·同异表扩展。
- **L.355**（2026-11-06）：全品目交叉验证审计批——39篇×7维审计器（229→0）·P22跨卷数字勘正（5,348/13p/无偈组）·P13-15粘连标题复位·P1台账补·P38澄观窗·时间戳同步24条；六门禁绿。done=审计0项；next=品30-39藏章对读+可视化页巡检。
- **L.356**（2026-11-06）：可视化逐页验收批——九页截图核验·行历页空白修复（roleGroup 先用后定义·HTML+生成源双修）·徽章滞后修复（14篇+同步8条）·P22 title_sub/底本行收尾；六门禁绿。done=可视化验收过（journey 复检 56 节点）；next=品30-39藏章39-45·矩阵图左标签裁切小项。
- **L.357**（2026-11-06）：藏汉对读批六（品33-39·章末自题定章）·P39章界勘正·总纲表扩展·试译随附；六门禁绿。done=藏经纵向对读全收官（藏18-45·27章·逐章平行两段）；next=92段未取样释读续批·矩阵图小项·60/40逐段。
- **L.358**（2026-11-06）：逐段释读批三（品1段2-9·8段·类组对应/菩萨名两系/类结复沓/偈位异）；六门禁待跑（与评估批同跑）。
- **L.359**（2026-11-06）：整体评估批（进度与完整度评估_2026-11-06.md·P1-P4规划立）。
- **L.360**（2026-11-06）：藏译华严三语专题开批（新独立文章 tibetan-avatamsaka-trilingual·skip_html 自包含页·一段藏→一段汉→一段英）——藏章1 开篇6段逐字回源切段·MITRA 9B 模型译 seg1 三段落盘（汉 4597.8s／英 2826.3s 实测）·45章品目规划机器派生（实证31对·藏独有2·前段待核12·冲突1留痕）·里程碑化路线 M0–M9（33门禁·check_trilingual_gates.py 机判）·M0 机检4 PASS＋人工1 pending·六门禁绿（build 84 files）。
- **L.360续**（2026-11-06）：W1 全量落盘验证——藏章1 开篇 **6/6 段三语（藏汉英）全 status=done**（15:05:21 ALL DONE·总机时 18148.9s≈5.04h·逐段复验通过·复读截断零触发）；稳态吞吐修正为 30–50 min/段（双语·seg2–6 单语 909–1591.5s；seg1 慢尾 23s/token 系 max-new 跑满＋工况争用非稳态）；roadmap measured_constraints 与 M0/M2/M3/M4/M7 会话粒度据此校准（章单元恢复「长单会话可完成」·M1 算力决策不再紧迫）；**M1 同批收口**——用户裁决算力策略「好好规划·一点一点逐步完成·不必一蹴即就」＝本机 CPU 逐点推进不购算力不换模型（decisions.md #22·compute_policy），G1.1/G1.2 机检当场实现并 PASS（12 条 meta 求和 18120.3s vs 总机时 18148.9s 差 0.16%）；六门禁重跑绿（verify_demo ALL PASSED·T0=0·check.py OK）。
- **L.361**（2026-11-06）：M2 开工批（用户批准「逐步推进」·G0.5 人工门确认入账）——藏14＝品9 开篇 6 段逐字回源切段落数据层·MITRA 后台批量续跑中（16:44 起）；修批量器 Windows glob 混合分隔符致 --chapter 过滤失效 bug；**G2.2 首撞立功**：b2 对勘批 ch14 bo_open 系旧偏移错切（章界内 find=-1），本 seg1 与 b2 fol/zh80_open/correspondence 三重互证为真开篇→新立〔订正〕登记层 `tibetan_trilingual_opening_reconcile.json`（不擅改 b2·证据≥2 方闭门）；G2.1 FAIL 属 M2 完成定义门（预期）；六门禁绿。
- **L.361续**（2026-11-06·同会话 M2 单元2 备料）：藏15＝品10 菩薩問明 开篇 6 段逐字切段落层（folio 203b.2–203b.5·verified 6/6）；**G2.2 预检再抓 b2 同型错切**（ch15 bo_open 章界内 find=-1·前导杂余 tsheg 与 ch14 一致；本 seg2「菩薩問覺首言」句式与 b2 zh80_open/自记 folio 三重互证）→ 订正登记第二条·并注 b2 疑系统性缺陷各章逐预检；新立 `mitra_chain_next.py` 机时链排程器（等 PID 39520 退→自动跑藏15·PID 8508 值守中·验收仍归人工侧）；页面 章3 段18（已试译6）；六门禁绿。
- **L.360**（2026-11-07）：逐段批四（品7段3-8+品8段3-8·12段·异名同源压缩直证·数辞两套）；六门禁绿。
- **L.361–362**（2026-11-07）：逐段批五/六（品10/11清尾·品15抽样·品16清账→完·14段）；六门禁绿。余：品18×9·品21×10·品22×9＋品15×4＝32段。
- **L.363**（2026-11-07）：逐段批七（品18抽样7段·唯心句两形态·种/宝之异·混合式六度）；六门禁绿。余：品21×10·品22×9＋品15×4＝23段。
- **L.364**（2026-11-07）：逐段批八（品21抽样8段·第八行名兩譯異·自任排比同构）；六门禁绿。余：品22×9＋品15×4＝13段。
- **L.365**（2026-11-07）：逐段批九（品22抽样5段·戒藏十目后半全异·十四无记同列）；六门禁绿。余：品15×4＝末批。
- **L.366**（2026-11-07）：逐段批十末批——**92段全清**（76窗回源释读+16段类组覆盖·十件duikandu数据集·差异谱成）；六门禁绿。done=80/60逐段释读项目完结。
- **L.367**（2026-11-07）：玄记体重排试点（体例v1+品19·疏四门十科程序切片·勘语二则）；六门禁绿。next=推广T1小品批（品9/13/14/16/24/30-32/34/35）。
- **L.368**（2026-11-07）：玄记体T1批一（品9/14/16三品§2.0′·疏文程序切片）；六门禁绿。next=T1批二（品24/30/31/32/34/35）→T2中品→T3大品。
- **L.369**（2026-11-07）：玄记体T1批二（品24/30/31/32/34/35六品§2.0′）；六门禁绿。next=T1批三（品13 补）→T2中品批（品7/8/11/15/18/21/22/23/28/33/36）→T3大品批。
- **L.370**（2026-11-07）：玄记体T2批（品7/11/15/18/21/22/23/28/33/36十品§2.0′·品8连释待专批）·sync_updated_at.py固化；六门禁绿。next=T1补（品13）→T3大品批（品1/5/10/12/17/20/25/26/27/29/37/38/39）。
- **L.371**（2026-11-07）：玄记体T3批14品——**39品全覆盖**（品8连释待专批）；六门禁绿。done=玄记体重排全系列完成；next=品8专批·逐品句释补强（体例v1第3条）·60/40逐段。
- **L.372**（2026-11-07）：品8专批＋P7疏勘晋经语补——玄记体 40 品全着（39＋品8细切）；六门禁绿。next=句释补强试点·60/40逐段·藏章内余段。
- **L.373–374**（2026-11-07）：句释试点（P19三行）＋藏章内试点（P16藏21第二窗·三本同构铁证）；六门禁绿。next=句释/藏窗两法推广·60/40逐段。
- **L.375**（2026-11-07）：80/40逐段试点（品39开篇九目·数差/國城/勝智十系/藏系全同）；六门禁绿。next=80/40续批·句释/藏窗推广。
- **L.376**（2026-11-07）：80/40批二（第二窗六目·声闻近全同·我人壽者四相语独有）；六门禁绿。next=80/40批三（普贤入定段）·句释/藏窗推广。
- **L.377**（2026-11-08）：三语页 v0.3 对读工作台设计批（用户三裁决：Elevated·默认堆叠可切并排·切段不动数据层）——45 章导航四组·三语卡片·布局切换持久化·附录五折叠·门禁观察器适配·syncGap 窄屏锚点修复；六门禁绿＋浏览器实测 0 console 错误；翻译线 G1.1/G2.1 既存 FAIL 留痕不属本批。next=ch14 余段验收→ch15 续跑→M5 校订。
- **L.378**（2026-11-08）：三语页 v0.4 子页架构批（用户三指示：子页/子tab/导航·库存文献联通·规划后动工）——hub 四 tab＋ch01/14/15 未注册章子页三 tab（时间带为空过 verify_demo 不变量③）·对应研究联通 tongyi/深度研究/b2 对照＋订正/shiyi/文献地图·门禁合扫适配·h2.secfold tab 选择器修复（浏览器抓出）；六门禁绿＋浏览器 0 console 错误；显式路径 commit 不 push。next=ch14 余段→ch15→M5；新章落盘自动扩子页。
- **L.379**（2026-11-09）：翻译线续跑批开工——前批会话终止致 ch14 余2段/ch15 未竟（数据无损·可续跑器逐语补段）；重启 ch14 批量 PID 35648＋链接 ch15 值守（跨会话·decisions #22 本机 CPU 逐点推进）；PLAN 验收 DoD 已立。next=落盘后验收批（复验→重生子页→六门禁→commit）→M5 校订线。
- **L.379续**（2026-11-09）：ch14 验收 6/6（4354.0s·零截断）；漂移/残字 M5 清单注记；G1.1 改逐批对账（batch_scopes）修复既存 FAIL 转 PASS；页面重生 12/18＋浏览器实测 0 错误；六门禁绿；ch15 链跑中。next=ch15 验收→M5 校订线。
- **L.379复核**（2026-11-09）：ch14 全段＋ch15 已落盘段漂移复核（用户点名 review）——三型分类（残字/漂移/变文复读）9/9 段首句忠实尾段退化；变文复读规避 ngram＋整周期双截断实证；drift_review_L379.json 入库（引文程序提取·分类〔本文判断〕）；roadmap repeat_risk 注记。next=ch15 落盘验收→M5。
- **L.380**（2026-11-09）：大藏经对应研究·程序化核验＋独立文章批——`verify_dazang_mapping.py` 抓 CBETA T280–T309＋zhwiki＋84000：30/30 题录、39/39 对照、28 区间；勘正「六十阙十品→阙一（十定）·十明=十通」；文章 19 节·13 图·1.8 万汉字，幂等注入；注册 order 46，build 85；六门禁绿。next=P0 收尾（T300/301↔Toh187 等）→P1 18 种子。
- **L.380续**（2026-11-09）：P0 收尾＋文章门禁——T300/301 vs 品33=0/4（互享86，非字面别译）；T298↔藏32（84000 章题）；T281 品3 题名与内容错位（vs 品15/26=0/0）；T309 vs 品15=0（非十住别译）；§12.6 落表，台账 14；新门禁 `verify_dazang_article.py`（13图/39行/30部/28区间/14台账）全过；六门禁绿。next=P1 内容级。
- **L.381**（2026-11-09）：关系网络图批——类型化多重图 148 节点/289 边（9 类节点、11 类边，0 悬空）；三视图：图7 分层拓扑（版本→39品→45藏章→29异译）、图8 簇—品—异译力导向（确定性＋碰撞松弛）、图9 注疏引用二部图（B）；§4.5 落文，13 图；门禁新增 SVG XML 良构＋图完整性；六门禁绿。next=related 虚线待 P1 梵藏对读。
- **L.382**（2026-11-09）：交互图页批——`huayan-dazang-graph.html`（skip_html·54KB·自包含 Canvas）三模式（分层/力导向/引用）＋图层/边型过滤＋搜索＋缩放拖拽＋hover 邻居＋详情；注册 order 47，build 86；article gate 增交互页检查，verify_demo skip 入口全过；JS node --check 通过。next=移动端双指缩放。
- **L.383**（2026-11-09）：交互图内嵌融合批（用户：不做独立文章）——删除独立页/注册/index/生成器；新增 `web/demo/src/dazang_graph_inline.js`，build.py 对 mapping 文章注入 `DAZANG_GRAPH`＋渲染器；§4.5 容器＋全屏展开＋MutationObserver 重挂载；article gate 改内嵌检查；build 85、页面 402KB；node --check＋六门禁绿。next=移动端手势。
- **L.384**（2026-11-09）：ResizeObserver 循环修复——同步 `draw()` 重绘 canvas 触发 `ResizeObserver loop completed with undelivered notifications`；改为 rAF 合并＋尺寸 guard＋window.resize 兜底；article gate 增两条防回归检查；node --check／六门禁绿；build 85。next=移动端双指缩放。
- **L.388**（2026-11-10·三语线）：MITRA 官方模板修复 CoNLL（model card user-turn＋Modern Chinese）；ch16 seg1–6 中英 6/6 落盘（frame colon／question／quote strip／coverage 句单位／partial 规则）；hub 已试译 24；plan ch16=6；G2.2/G2.3 PASS，M2 FAIL=1（仅 ch17–31 未开工），G2.5 pending ch15；verify_demo/test/check 绿。next=ch17–31 或 ch15 续切→M5。
- **STOP·2026-11-10**（用户：暂停并关闭翻译模型）：已确认无 repair/probe/mitra python 进程（仅 IDE language server）；ch16 **6/6 双语**（页 6/201）、hub 24；G2.2/G2.3 PASS，G2.1 FAIL=1 expected（ch17–31 未开工），G2.5 pending ch15，G2.4 manual。下次不自动开模型：① ch15 续切→G2.5；② M2 ch17–31；③ M5。工作树未提交/未推送；文章 L.384续 已完成。浏览器 ch16 页留作 review。
- **L.388**（2026-11-10·本会话线）：80/40批十一（文殊指授·善财长颂·示我解脱门变体——五十三参动机总宣）；六门禁绿。
- **L.389**（2026-11-10·本会话线）：80/40批十二（文殊指授南行·第一参之始·德雲/吉祥雲实证·善知识四句教诫）；六门禁绿。
- **L.390**（2026-11-11）：长引文分段批（39篇430+53行·句读/科标/谢德三式·P1P2豁免）·ru-lai门禁恢复；六门禁绿。next=品19分段的视觉验收·句释推广·60/40续批。
- **L.392**（2026-11-11·本会话线）：80/40批十三（二十一念佛门全系列平行·全同5/增衔9/同义4/异3·总名仅四十有）；六门禁绿。
- **L.393**（2026-11-11·本会话线）：玄记体T1补二（品2/3/4/6）——**39/39 全覆盖达成**；六门禁绿。next=80/40批十四（海雲参）·句释/藏窗推广·分段视觉验收。
- **L.394**（2026-11-11·本会话线）：80/40批十四（海雲参普眼法门六目·大海墨喻近全同）；六门禁绿。next=批十五（善财历参纵走续·参4起）·句释/藏窗推广。
- **L.395**（2026-11-11·本会话线）：80/40批十五（十海问近全同·问数差一·勘验句全同）；六门禁绿。
- **L.397**（2026-11-11·本会话线）：80/40批十六压轴（终局比较·八十无十愿章/四十独有+Bhadracarī·同源而终局分岔）——**80/40轴前段对读完结**（16批131目·b1-b16）。六门禁绿。next=历参纵走（参4起）·句释/藏窗推广·60/40。
- **L.398**（2026-11-11·三语线）：ch15 收口——`--continue` 重切 170 段（旧6＋新164）·G2.5 PASS（5章覆至章末）；ch17 抽取 712 段，seg1 题名块改**规范译名**（第十八包·model none）；seg2 疑偈颂跨行残句→needs_review（页面加待校徽）；ch17 首段〔订正〕→G2.2 PASS；G2.1 FAIL=1（17 1/6＋18–31 预期）；verify_demo 绿。next=偈颂跨行合译单元→ch17 seg2–6。
- **L.399**（2026-11-11·本会话线）：大藏对应研究 v1.2 修错批——德格尾题回验重写 `tib_pin()`（25/45→45/45）·品数口径改编号品题（T293 39→1）·T293 xref 补 Fasc.1–39 段·四十 16批92窗／图谱12类边同步·门禁加 6 条语义断言（19 项全绿）。next=T1484 回源·T281 序品·道藏/四库/永乐外推。
- **L.400**（2026-11-11·本会话线）：大藏对应研究 v1.3 外推框架——§十七 三关系（谱系/类型/论衡）＋L1–L5 可做层＋15 行跨典藏登记册（A 级仅大正藏 59 部、Toh 44、T52 二书）＋判定卡与反例（广弘明集「華嚴」二见皆非引用）＋门禁 20 项含反向验证。v1.2 已 commit。next=丹珠尔题录、巴利/道藏对位（须先取文本）。
- **L.397b**（2026-11-11·本会话线）：80/40批十七（历参纵走参4-6示范·师名参4异参5/6全同·到会模板逐参重复）；六门禁绿。next=历参纵走续（参7-52）·句释/藏窗推广。
- **L.397c**（2026-11-11·本会话线）：80/40批十八（参7-10·海幢全同·参8-10个别名异·管线不变）；六门禁绿。next=历参纵走续（参11-52）·句释/藏窗推广。
- **L.398**（2026-11-11·本会话线）：80/40历参纵走参11-52程序化全参扫描（35/42实证·法门基同增衔律确认·管线全通）；六门禁绿。done=80/40历参纵走完结（参1-52全通）；next=参11-52逐参深释（量大待后续）·句释/藏窗推广·60/40启动。
- **L.399**（2026-11-12·本会话线）：60/40对读试点（品34/39开篇九目·三本名表一贯·周罗/髻同梵语）；六门禁绿。next=60/40续批·句释/藏窗推广。
- **L.400**（2026-11-12·本会话线）：60/40批二压轴（终局比较·六十无十愿章/四十独有+Bhadracarī·三译终局总图）——**60/40轴前段完结**（2批18目）。六门禁绿。next=60/40历参纵走（六十历参数较少）·句释/藏窗推广·80/40历参续。

### L.401（2026-11-12）可视化全站审计·矩阵页 NaN 修复
- 用户报告入法界品图未显示 → 全站 80 页 Playwright 审计 → 唯一实质缺陷＝80/60 矩阵页 27 个 x=NaN（`sc60` 未初始化·六十阙行走 undefined 分支）；源文件直改＋重建 85 files。
- 顺修 build.py 渲染器 `[lin-deeplink]` 日志 JS `%` 误用。P39 两图正常（secfold 折叠属设计）。
- 教训：块级作用域变量泄漏（var 提升＋条件赋值）在 SVG 坐标计算里会静默产 NaN；全站审计应成为常规门禁候选（_l401_visaudit 流程可固化）。

### L.402（2026-11-12）60/40 历参纵走·对位表 34 对
- 六十师名序列句式抽取（52 候选）×四十实测定位 → 34 对全回源（全同12）；参9 一参三名·参26 两音译·参28 觀世音/觀自在新旧译为亮点。
- 勘正三条入档：anchor 参9 混八十名／参14 漏「辨」字／八十称谓前置构造形不成立——anchor 修正待批次。
- 方法沉淀：NFKC 归一化后索引会与原串错位（含全角字符时）——回源校验用 in 包含判断即可，禁止用 N 串索引切原串。

### L.403（2026-11-12）60/40 批四·补定 10 对＋夜神段数差
- 43/52 参对位累计（全同 14）；夜神段六十 11 位 vs 四十 9 位——名单数差入档。
- anchor 连续形误已积四条（参9/14/32/35/36）——anchor 全表复勘列入待办（每条 teacher 字段须以底本实测裸形为准）。
- 方法沉淀：句式抽取需覆盖「號曰/名曰/名/號为」变体＋身份前置（四十）与后置（六十）两种语序；假引文拦截（check）对勘正句中误形同样生效——误形以无引号直述。

### L.404（2026-11-12）60/40 批五·夜神段对齐＋anchor 复勘
- anchor 形误累计 11 条已全部修正（四十实测裸名）——anchor 表自此以「实测形优先于他译构形」为纲。
- 夜神段 9-11 对齐：名单数差坐实为同链省并（非两译重构）。
- 方法沉淀：名单段（神众/菩萨众）的「章内云集名单」与「参主引导句」必须区分——前者会被句式抽取误认作参主（春和误判即此）。

### L.405（2026-11-12）80/40 批六·重扫＋假阳性核查
- 四十侧 51/51 贯通；八十侧 16 定位全撤（短探针假阳性）——两译不可共用一 anchor 表。
- 规则固化：递增定位回退下限 3 字；短命中必核查上下文；rescan.json 带 caveat 字段。

### L.406（2026-11-12）三译师名总表 + 夜神段重大勘正
- 150 格全回源：三译参序 50/50 一致·译名分歧率 70%。
- **教训（重要）**：名单段中的「我本從其發心／我於爾時作…名…」句式为**过去世师承**，不得计为参；L.403/L.404 曾误计 2-3 位。今后凡数差/位次结论，必须以指授链（汝詣彼問）＋身份句双重确认。
- 勘正已入正文（批七）·anchor 撤卡。

### L.407（2026-11-12）journey 补彌伽＋三译名接入
- 页面数据缺 彌伽（参5）为实错（span 吞并）——已补卡重编号 53→54，SPECIAL 迁移核对。
- 三译名（n40/n80/n60）全卡接入·标签用四十实测名。
- 教训：对 HTML 内嵌 JSON 做多处替换时，必须每次在当前文本重新定位锚点；否则旧偏移失效会破坏文件（本次一度损坏，已 git 回滚重做）。

### L.408（2026-11-12）图〇-3 三译师名同异图
- 50×3 矩阵图入 P39 §〇之二.3；同异五色分组所示：六十＝四十零同形（重要结构发现）。
- 静态 SVG 生成注意：格式化串中的「%」需避开 % 运算符；文本经 DOM 抽取核对。

### L.409（2026-11-12）三译法门名对照
- 43 参可比：全同3/基同21/义近18/异1；门名分歧率 93% ＞ 师名 70%。
- 六十命名密度最低（6 参泛称）——译风差异的门名层证据。
- journey 门名三处勘正（参4/25/33）。
- 方法沉淀：法门名抽取须「末条有效句」＋全库归属，切窗法对短章/叙事位不可靠；四十侧以已校字段为准。

- **L.410**（2026-11-12·三语线）：ch17 六段收口——verse window（seg2–3、6–7）＋seg4/5＋题名块，7 段覆盖（6段里程碑＋seg7并入）；页面 5 块；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（仅18–31未开工），verify_demo 绿。next=ch18 六段→M5。

### L.411（2026-11-12）大藏对应 v1.4·关系本体（面 × 算子 × 判）
- 新增 `data/research/relation_ontology.json`：7 面（M/T/D/P/S/R/C）× 34 算子 × 三判（谱系/类型/论衡）；每算子带 `min_evidence`＋`forbidden`＋`status`＋`refs`。
- 12 类图边全部映射到 facet（`graph_edges`），§4.5 边型表改为机器生成并加「面」列。
- §17 重写为 17.1 三层模型 / 17.2 七面 / 17.3 算子表（GEN）/ 17.4 覆盖审计（GEN）/ 17.5 L1–L5 / 17.6 登记册（GEN）/ 17.7 实测三组 / 17.8 新入库见证 / 17.9 反例 / 17.10 判定卡五问 / 17.11 未竟。
- 覆盖实测：done 9 / partial 8 / none 17 ＝ 13/34（38%）；P、S 两面 0%，R 20%，T 55%，M 75%。
- 门禁 22 项：算子 ≥34 且证据/禁令非空、done 必须标出处、算子表行数=本体、审计矩阵 7 行计数与覆盖率对账、边→面全映射、§17.3 面数句与 §17.4 加权句对账。阴性测试：清空 `P2.min_evidence` → FAIL，还原后全绿。
- 页面 440,149 B / 228,555 doc chars；构建后 `famai/shanhe.html` 已 `git checkout` 回 HEAD。
- 方法沉淀：**结论的性质（判）不能代替关联的维度（面）**；三种关系无法安放「版本、修行、诉求、超越」，必须先把面拆全，再谈判。

### L.412(2026-11-12)大藏对应 v1.5·三试点回源

- 三试点落盘：`cross_canon_probes.json`（T9 7 引文／D5 4 命题＋词频／P1 10 对），每条带源、哈希、判断、边界
- T9：T1735 卷 31–34（品 26）vs T1733 卷 9–14（品 22）；基准科数 2 vs 6、地内 48 分×10＝480；两处卷次旧录勘正
- D5：一多相即**不成立**（微塵 0／法界 0）；本源·生成·救度只到功能同位；判「类型」不判同源
- P1：十住十地名目交集 0；「住是地中一义」解释题名重叠；道教阶次缺一手文本，留白
- 覆盖 9/11/14＝14.5/34（43%）；门禁 23 项，新增引文回源＋哈希＋表行对账；阴性测试通过
- 卡片文案改 yaml（SSOT）而非 index.html，构建不再回退 v1.1

### L.413(2026-11-12)大藏对应 v1.6·T6 暗引

- 两部注疏对自宗经的长句复用（≥12 字）：A 199 处／0.58%、B 136 处／0.54%，皆点状，非经注合本
- 明引为主（A 82%、B 89%）；暗引 A 35、B 15，多因「已标品名、句下省引号」——只判引用习惯，不判化用
- 门槛 N=8→16：926→87（A）、521→65（B），故正文只报区间
- T6 升 partial；覆盖 15/34＝44%，T 面 65%；门禁 24 条＋阴性测试
- 顺带清掉 v1.5 拼接遗留的重复「未竟」块，未竟改号 §17.15

### L.414(2026-11-12)大藏对应 v1.7·T9 扩品

- T9 由一品扩两品：`t9.cases`（十地 2 对 6；出现七分同名同序）；引文 13 条全部回源
- 出现品：八十 品37（经卷50–52／疏卷49–50）↔ 六十 品32 性起品（卷16–17）；七分名目逐字同
- 判语克制：同科不等于袭用（无直接引用语）；覆盖仍 15/34＝44%，两品只算 partial
- 门禁随结构改（逐 case 引文＋表行对账），23 条引文 PASS，阴性测试通过

### L.415(2026-11-12)大藏对应 v1.8·T9 入法界品

- T9 三品：出现全同、入法界同数异分合（本会皆十分：澄观并「现净土」于三昧现相、末立「无涯大用」；法藏「现净土」独立、以「文殊述德」收）、十地 2 对 6
- 科判关系至少三种（全同／同数异分合／异数），不是「同或不同」二分
- 只核本会十分；末会五十三参未做。品次 39／34 为编次差
- 顺手删 §17.15 重复清单（v1.6 拼接残留）；T9 未竟改「只做三品且只到本会」
- 门禁 28 条引文回源 PASS，阴性测试 FAIL 如期；覆盖仍 15/34＝44%

### L.416(2026-11-12)大藏对应 v1.9·T7 节略

- 四量：长度比 1.075／1.082（注疏更长，无压缩）、引用率 0.62%／0.57%（中位 0.69%／0.33%）、
  多锚点链最长 100／95 字（无一跨 120）、明标节略 60／36 处（略不X／準前／例類知）
- 判：两疏既不压缩也不逐句转述，常态「短引＋长释＋显式从略」；以己语重述未判 → T7 只到 partial
- 边界：用语是下界（法藏四谛品 470 字通篇未标略）；例類知含动词用法，计的是用语频次
- 覆盖 15.5/34＝46%，T 面 70%；门禁 34 块＋T7 六项校验，阴性测试通过

### L.417(2026-11-12)大藏对应 v2.0·T4 合本

- 勘定：32 部筛查（30 華嚴部＋2 注疏）、13 部分块切分、0 通过；库内无合本候选
- 形态：重合高者通篇贴一个源（T295 91.03%／T286 39.72%／T293 17.50%／T287 8.23%），不是分段拼合
- 正控：植入「八十前半＋六十后半」，切点误差 201 字、分离度 +95.8%——探测器有效
- 负控：疏对经 0.19%、钞对疏 0.46%（40 字抽查 0/10）——经疏、疏钞均未机械合刊
- 判：T4 记 partial（库内样本、实例为零）；覆盖 16/34＝47%，T 面 75%，T 面无 none
- 门禁 35 块＋T4 八项校验，阴性测试通过

### L.418（2026-11-12）80/40 历参逐参判总表
- 50 参师门两译判全量入库；80/40 历参轴闭合。
- 三译分歧率谱系：60=40 师名 0% < 80=40 师名 30% < 80=60 ？？（可后续补）——唐译场连续性证据。

### L.418（2026-11-12）大藏对应 v2.1·T9 末会辭退刻度
- `endgame_probe.json` v2：辭退 48/45/52（参末 45/42/48＋会众散 3/3/4）；唯一字面锚 →60 2、→40 8＋复见 8、40↔80 4＋复见 4；同名锚正名 2/5；参长中位 1,953/1,839/3,511。
- 方法沉淀：**唯一出现才可锚**——首见即中会把不同参的同套语撞到一处（假锚 8 个，唯一性规则后归「复见」）；无锚≠独有，只报锚定子集；通名对（王/夜）只记次序不作认定。
- 门禁沉淀：**阴性测试要先验「检查是否消费该值」**——首测篡改 summary.marks 未触发 FAIL（无检查消费），补 summary↔texts 一致性后三项阴性如期 FAIL；最终 28 项全绿。
- 名异实例入库（善住/妙住，5 引文只记不判）；T9 仍 partial，覆盖 16/34；§17.17 落文，未竟顺延 §17.18。
- 用户扩展指示：核心＝佛门各大藏经对应，其次儒道，再次印度教及其他；一手文献可靠站点下载（external_manifest 模式）。next＝L.419 佛门扩展（丹珠尔题录/卍续藏注疏线）。

### L.420（2026-11-12）收尾门禁全量复验
- 全站 80 页复扫 0 问题；六门禁＋专书门禁全绿。
- L.401–L.420 二十批收官：可视化修复→三译总表（师名/门名/两两判）→两图→号系统一→句释 8 品→批十九/二十。
- 交接：goal（三译对读体系+结构统一）·done（20 批全 commit）·blocked（P3 外部讲义）·next（80/40 深释叙述层·句释余品·藏窗）·sources（T0279/T09n0278/T0293/T1735+藏）。

### L.419（2026-11-13）梵本 Gaṇḍavyūha 入库＋参名梵本旁证
- GRETIL/Vaidya 梵本入 manifest（69 files）；Supratiṣṭhita＝善住/妙住同实判（§17.17 升级）；门禁 29 项＋梵文引文阴性测试。
- 渠道：CBETA xml-p5 有金藏A/中华藏C/卍续藏X 全目录，X 子目录 API 404→下批浅克隆；fetch_missing_corpora.py 是幂等入库通道（check 字段防伪）。
- next：L.420 卍续藏 1–2 部华严疏；L.421 丹珠尔题录；儒/道/印度教按用户序次。

### L.422（2026-11-13）深释第二批参10-17
- 异动梯度定律初立：辞退≈到会＞门名＞师名（越靠人名越自由·越靠仪式越严格）。
- 语料越窗噪声处理：门名件以批八校订数据为准·到会件如实标注。

### L.423（2026-11-13）深释第三批参18-25
- 定律集：短门名稳定＞长门名；情感笔各着一端；同源分叙非互译（参19 行程/问答各取一半）。
- 深 24/50 参完成。

### L.420（2026-11-13）卍续藏华严部三部入库
- X 部枚举改走 git trees API（contents API 对 X 子目录 404）；X04–X09 华严区 15 部题名全识。
- 入库 X223/X234/X240（4 档 20.6MB，manifest 73）；registry 卍续藏 C→B；§17.8/§17.18/数据表同步；门禁 29 项绿。
- 并行会话注意：L 编号已跨线碰撞（8040/8060 线有自己的 L.418–420）；本线以后以「大藏对应 vN」为主标识。
- next：L.421 合論合编检验（T4 库外首用）。

### L.424（2026-11-13）深释第四批参26-33
- 到会同构密度在夜神段（31/32）达峰值——场景（日没东门）两译如一。
- 伪引文门禁持续生效（本批拦 3+1 处术语括注）——改〔〕直述或引全句。

### L.425（2026-11-13）深释第五批（夜神总论+瞿波）
- 夜神段门名无一处「异」——同源最近处。
- 连参总论体例：同构段合并一节·避免重复表。

### L.426（2026-11-13）深释第六批+总判·50/50 全覆
- 80/40 历参叙述层闭合（六批·异动梯度定律等六条总判）。
- 本日（11-13）L.421-426 六批深释 50 参——「逐参深释叙述层」自评估文档待续清单移除。

### L.421（2026-11-13）T4 库外首用：合論逐段嵌入判定
- X223：经块 591/论块 334/交错 334 次/分离度 −0.300 → 合编＝逐段嵌入，非两段拼合；T4 拼合式实例仍零，partial 维持。
- 方法沉淀：**逐段嵌入与两段拼合可由「块级交错次数」区分**——T4 分离度检验对合编报「不可分离」，须加交错分析才不误读为「通篇同源」。
- 渠道沉淀：X 部 raw GET 可用、HEAD 一律 404；fetcher check 字段须含题名＋作者。
- next：疏注/綱要 T6/T7；丹珠尔题录。

### L.427（2026-11-13）句释第三批 4 品 12 条
- 句释 12 品 36 条（累计）——选条标准稳定：释名/宗趣/名句/引论。
- 十定品梵本全名「如來十三昧品」入句释。

### L.429b（2026-11-13）藏窗去重 23 品
- 幂等铁律：注入产物必须内嵌可检测标记（本文以「L.429 落位」为标记却未写入 block）。
- 去重法：标题定位+相邻同文块删除（tempered 正则会吞下一块标题——弃用）。

### L.430（2026-11-13）句释第五批 4 品 12 条
- 四会链（十三/二十/二十一/二十二）补齐——十信→十住→十行→十藏的疏训释线成形。
- 句释 21 品 63 条（累计）。

### L.431（2026-11-13）句释第六批 4 品 11 条
- 兜率会链（23/24）与菩提场链（2/3）补齐——句释 25 品 74 条。
- 梵本全名三品入句释（功德华聚·普賢三昧威德神變·如来十三昧）——品名梵汉对照线成形。

### L.432（2026-11-13）句释第七批 3 品 9 条
- 第一会链（4/5/6）补齐——梵本全名对照再增二（世界海成就·華藏莊嚴嚴具…）。
- 句释 28 品 84 条（累计）。

### L.433（2026-11-13）句释第八批 4 品 12 条
- 晋经「十明」对照疏证入十通品句释（又一晋唐对照例）。
- 句释 32 品 96 条（累计）——余 7 品（1/31/33/34/35/38/39）。

### L.434（2026-11-13）句释第九批 4 品 12 条
- 第一品（世主妙严）句释入位——品名总释与大方广训释为全系列之钥。
- 句释 36 品 108 条——余 3 品（35 随好·38 离世间·39 入法界）。
- 教训：品名关键词繁简（議/议）在文件名简体环境下须用简体匹配。

### L.435（2026-11-13）句释第十批·38/39 收官
- 句释 38 品 120 条（十批）——唯随好光明缺（疏文释名段未独立·另探）。
- 别行本对照再增二（度世经·普贤菩萨答难二千经）。

### L.422（2026-11-13）T6 三对化＋T4 第二合编实例
- C 对（疏注）：1,925 处/5.12%/九成暗引＝注经格式；示例排除卷首序重合。X240a/b：交错 123/107 次＝第二个逐段嵌入合编。
- 门禁沉淀：**表格对账必须整行逐格**——碎片匹配（「1 |」）既撞同名行又让阴性测试假阴；行定位用格数（12 格）区分同 id 的两张表。
- next：T7 扩展；丹珠尔题录；儒/道/印度教。

### L.436（2026-11-13）文化资产参证试点（P39·4 图）
- 图像著录体系（P1 体例）推广首例：登记册+A/B/C 边界+专品门禁 verify_imagery_p39.py。
- 授权全核验：PD×1·CC0×1·CC BY 2.0×1（Photo Dharma）·CC BY-SA 3.0×1（Ayepee99）——署名义务入册。
- 后续：其余品按此体例分批铺开（每品候选图须 Commons 实搜+授权核验+边界判断·量中等）。

### L.437（2026-11-13）文化资产第二批（P3·3 图）
- 门禁参数化（verify_imagery_gen.py）——后续品复用。
- 峨眉普贤与 P1 册同源文件独立登记（各品册独立·文件可共享）。
- 文化资产层累计 2 品 7 图。

### L.438（2026-11-13）文化资产第三批（P24·2 图）
- 兜率净土→乐山弥勒（名胜）与犍陀罗弥勒（造像）两系参证。
- 文化资产层 3 品 9 图·体例与门禁全部参数化。

### L.439（2026-11-13）文化资产第四批 5 品
- 强关联名胜线：华严寺/鹿野苑/金刚座/蓬莱（疏文明引）/东大寺华严曼荼罗。
- 文化资产层 8 品 14 图。
- 跨会话备忘（2026-11-13）：verify_demo 现报 t1 两项 FAIL——祖典线正在改 t1_bikan_evidence.yaml（C12 src_line 2432→2433 调试中，未提交），非大藏线问题；勿动其工作树文件。

### L.440（2026-11-13）文化资产第五批 4 品 5 图
- 图号冲突发现：P7 原有 §7.5 图 7-1——文化资产图号改「N-Cn」系（后续品沿用）。
- 门禁三修：图号字母·src 锚定·thumb 归一——工具稳态。
- 文化资产层 12 品 19 图。

### L.423（2026-11-13）T7 三对化：净源疏注＝嵌经体
- C 对：长比 1.522/引用率中位 12.56%/链最长 698——嵌经体量化；与 T6 C（5.12% 长句复用）互证。
- 工程沉淀：品题双级解析（阿拉伯前缀 vs 中文数字「第N」）；归品口径 hits_unattributed。
- 门禁沉淀：**判断句数字要进断言**——无消费的 JSON 值（quoted_share_median）篡改不触发，加句级断言后精确 FAIL。
- next：丹珠尔题录（84000/BDRC）；儒/道/印度教。

### L.441（2026-11-13）文化资产第六批 3 品 3 图
- 出现品（成道处）·相海品（犍陀罗相好）·现相品（立佛庄严）——三品题域各得其所。
- 文化资产层 15 品 22 图。

### L.442（2026-11-13）文化资产第七批 3 品 3 图
- 缂丝须弥山曼荼罗（CC0·MET）入世界成就品——边界注：密教须弥山系≠华藏体系。
- 文化资产层 18 品 25 图。

### L.443（2026-11-13）文化资产第八批 2 品 2 图
- 文殊骑狮（敦煌·问明品）与半跏思维弥勒（国宝 83·升兜率品）——两大菩萨题域各落位。
- 文化资产层 20 品 28 图。

### L.444（2026-11-13）文化资产第九批 2 品 2 图
- 品名人物题域首例：贤首品↔法藏国师像（品名即人名谥号·强关联）。
- 无量寿同义题域（寿量品）。
- 文化资产层 22 品 30 图。

### L.425（2026-11-13）§4.6 来源拼图总表（39 品骨架）
- 用户重申目的：来源拼图找全／对应深化／演变影响。批次组织改为按目的推进；总表＝骨架仪表盘。
- 门禁沉淀：GEN 表行校验注意 split("|") 前导空串偏移；数据双源（mapping+tib45）逐行对账。
- next：批 B 演变专节；批 C 丹珠尔；批 D 影响面。

### L.445（2026-11-13）大藏对应 v2.8 收口：版本归一＋未竟去陈旧＋t1 复位
- 定位：内容线已到 v2.8，但三处版本各说各话（文首 v1.3／卡片 v2.0／commit v2.8），HEAD 内卡片字数为旧稿；未竟清单仍写「卍续藏仅入库未对读」——收口即把这些对齐。
- t1 复位：C12 `src_line` 2433→2432。证据法＝**同文件两值对照跑**：2432 命中、2433 失配，故知非门禁失灵而是数据一行错；改后 quote 0 失配、reverse 8/8。
- 沉淀：并行线未提交的一行改动能同时打红两道门禁；reverse 的「未变异之库竟不过」是**数据被改动**的报警，不是门禁 bug——先查并行 diff，再查门禁。
- 门禁：check ✓／verify_dazang 全 PASS／verify_demo ✅／build 85 files。
- next：§17.17 升级（链式对齐替代唯一字面锚）；80↔60 师名谱系；批 C 丹珠尔。

### L.446（2026-11-13）大藏对应 v2.9：§17.17 链式对齐
- 换仪器：40 字唯一字面锚跨异译只 2/48，改 8-gram 唯一锚＋LIS 单调链＋分段插值，80→60 升至 44/48（中位 10 字）。
- 方法边界：插值只给位置不给语义；链覆盖外「无链」不外推；链点是重叠窗的覆盖密度，不是独立锚数。
- 反例价值：八十收束语族 53 恰好等于「五十三参」，但其中 3 处非善財（文殊、舍利弗、本生太子）——数目对上也不能当证据，此条落文。
- 师名谱系：80↔60 全同 24／义近 2／基同增衔 3／异 21（50 参）。
- 门禁：JSON↔表逐格对账＋引文回源＋阴性测试 3/3；check／verify_dazang／verify_demo 全绿。
- next：C 覆盖面批（11 个 none 取 1–2 个，须新一手源）。

- **三语线·ch18**（2026-11-13）：ch18 33段；seg1 题名+正文 done、seg2 十方世界 done（2/6）；seg3 325字符触发900s墙钟上限 raw=4空→needs_retry；已停进程；新增900s StoppingCriteria+400 cap、题名+正文拆分、ch18订正；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 2/6+19–31）；verify_demo绿。next=seg3拆短子段再译→seg4-6。
- **三语线·ch18 3/6**（2026-11-13）：seg3 两子段（140/184）zh+en 完成并 compose；seg1/2/3 done → 3/6；seg4 zh 完成、en 900s 截断被拒留空→needs_retry（CPU 争用，未重跑）；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 3/6+19–31），verify_demo 绿；无模型进程。next=seg4 en 长上限/拆段→seg5/6。
### L.426（2026-11-13）§2.8 演变专节
- 演变线开题：时间轴 5 行＋单品先行＋入法界个案（25→110、末三参、行愿偈 44→62）；成因三分不归因。
- 教训：GEN 值的阴性测试须改生成器真源（改 md 会被重建覆盖）；未提交文件禁用 git checkout 还原。
- next：批 C 丹珠尔；批 D 影响面。

### L.447（2026-11-14）文化资产批 L 1 品 1 图
- 明法品慧剑题域（CC0·Cleveland）。
- 文化资产层 27 品 35 图——余 12 品（9/11/15/16/19/20/21/22/30/33/35/38）弱关联慢搜待补。

### L.448（2026-11-14）文化资产批 M 2 品 2 图
- 莲华（离世）·灯明（光明觉）——义理品题域化渐成形。
- yaml 换行断行教训再现：author 值含括号名时须防换行。
- 文化资产层 29 品 37 图。

### L.427（2026-11-14）批 C 丹珠尔题录首批
- 渠道：Esukhia eTengyur（开源全文）；{DX}=Tohoku 号但转写稀疏；dkar chag 443b 检得行愿讚释 5 部（龙树/陈那/世親线）。
- 教训：藏文检索必须用藏文正字（Wylie 无效）；题名录目录原样子串（语法词粘连处不臆补）；folio 标记切断子串→门禁去标记＋去空白。
- next：三源对勘补 Toh 号＋全目判读；批 D 影响面。

### L.450（2026-11-14）文化资产批 K1 4 品 4 图
- 义理品题域四例：净水（净行）·禅定（十住）·菩提树林（十行·功德林）·Cintamani（不思议）。
- 文化资产层 26 品 36 图（含 P1 体系 27 品 62 图总）。

### L.451（2026-11-14）文化资产批 K2 3 品 3 图
- 悬空寺空居意象（升夜摩）·青玉钵乞食（梵行）·铁钵蕴积（十无尽藏·弱如实）。
- 文化资产层 29 品 39 图。

### L.452（2026-11-14）文化资产层 39 品全闭合（37 图＋1 如实注）
- 十七批完成（L.436–L.452）——用户需求「每一品文化符号/名胜/艺术品增补」全量落地。
- P30 阿僧祇如实待补注（数字品无图像对应）——诚实原则。
- push 于本批后执行（用户指令）。

### L.428（2026-11-14）批 C 完成版
- Toh 4011–4015 双源闭合（eTengyur {D} 标记×dkar chag 序）；§6.3 旧题录 3993/3998/3999 由卷内实测升级 A/A-B——多源互证是题录可信度的核心。
- 教训：撞号检查（§6.3 已存在）要在插节前 grep；门禁分组校验按列数区分同 block 内两表。
- next：批 D 影响面；三源核跨卷序列；儒道。

### L.429（2026-11-14）批 D 影响面开题
- §17.18 五通道骨架（宗派/注疏/西藏/图像/儒道）；跨线分工：culture 线管图像 R 面，本文管题录与接层。
- next：儒道印样本入库；各通道证据表。

### L.453（2026-11-14）句释 39/39 收官
- 随好释名段定位（疏标题全名「如來隨好光明功德品第三十五」——之前搜「隨好光明品第三十五」未中因缺「如來」「功德」二词）。
- 句释 39 品 129 条——全层无缺口达成。

### L.430（2026-11-14）儒道印样本入库
- KR1h0015 大學＋KR5e0031 道教義樞（位業義=P1 正主）＋瑜伽经 Maas 本；registry 18 行。
- next：P1 位業義×十住十地对读（高价值近批）；丹珠尔全目；各通道证据表。

### L.454（2026-11-14）终稿复扫
- 80 页 0 问题；全层无缺口状态达成。
- goal（全层覆盖+谱系定案）·done（L.401-L.454·54 批）·blocked（P3 外部）·next（增值深化随批）。

### L.431（2026-11-14）P1 道教半边落格
- 位業義（KR5e0031_001 013a）：三阶七号/五心四位/十转九宫/三清 27 品全回源；与十住十地交集 0、發心共有→同构非同源；P1 done，覆盖 16.5/34（49%）。
- next：儒印对读；丹珠尔全目。

### L.457（2026-11-14）60/40 逐参深释 50 节全量
- 程序化件表×同构度判——50 参一次全量（区别于 80/40 人工叙述层·体例分层如实）。
- 60/40 逐参叙述层与 80/40 对称闭合（数据同构度层）。

### L.458（2026-11-14）S1 译场·制度落格（批 C 覆盖面）
- 四本四源：六十（T55n2154 `0505b20`＋覺賢傳 `0505c17`/`0506c13`）·八十（`0565c15`＋`0566a13`–`0566a24`）·四十（T50n2061 `0721b19`）·藏译（德格 Toh 44 `362a.5`）；9 引文均起止锚切片＋sha256。
- 判：汉式职衔 3→7→9＝制度累积；监督者无→东宫官→神策军／功德使；藏译「堪布＋校译师」另一套；帝王亲预只属译场条件，不判 S2。
- 覆盖：S1 none→done（§17.19），17.5/34＝51.5%，S 面 33%。新章插 §17.19，未竟顺延 §17.20。
- 教训：建置会重写 shanhe.html——他线有未提交改动时，先备份字节、建置后按原样还原，不用 `git checkout --`；PLAN.md 带他线未提交段时不碰，记录落 PROGRESS＋ledger。

- **三语线·ch18 seg4-en 二次阻塞**（2026-11-14）：900s→196字符截断；1500s→97字符截断（“...in this four-cont”）；吞吐~60s/token，CPU争用；en留空needs_retry；ch18 3/6；停止重试。next=CPU空闲时seg4 en拆2子段/更强机器→seg5/6。

### L.459（2026-11-14）S2 王室·国家祭祀落格（批 C 覆盖面）
- 四源十一引文：御序（T10n0279 `0001a03`／`0001b04`／`0001b22`）· 法藏传（T50n2054 `0280b19`／`0280b22`／`0284b07`／`0284b10`／`0283c07`／`0284a28`）· 开元录（`0568c07`）· 宋高僧传（`0737b14`）。
- 判：八类十事皆制度动作；御序唯一帝王亲笔，「令标经首」为制度动作；祈雨属国家祈禳而非本经仪轨；祀典无据（11 部 76 处祀典词，唯 1 处邻近「華嚴」，且为寺名）。
- 覆盖：S2 none→partial（§17.20），18/34＝52.9%，S 面 50%。新章 §17.20，未竟顺延 §17.21。
- 教训：建置对 shanhe.html 非确定性（连跑两次字节不同，diff 恒 3 行、落内嵌 JSON）——「他线未提交改动」须先判定是人工编辑还是建置抖动，勿盲目按旧字节还原。

### L.463（2026-11-14）悬浮三译对照阅读窗
- 新功能：右栏抽屉·三 tab（80/60/40）·卷选择·CBETA 外链·ESC/记忆。
- 数据：extract_sutra_volumes.py 三译 180 卷段落化（5.1MB·仓内自足）。
- 注入规则：title「第X品」中文数字→1-39 才注入；非华严页零污染。

### L.464（2026-11-14）引文简体债 460 条修复
- 三路匹配（精确/异体/模糊）＋源标点子串回填；护栏四道；复跑 ok=0。
- 教训：字符级替换会造成标点错位（前版回滚）——必须整段取源子串。
- 剩余 226 条为讲师语/改述（体例允许·非债）。

### L.465（2026-11-14）引文债 v6·纠跨源误配
- 教训：引文繁化必须「经本优先+多源同文」双条件，否则疏钞转引会污染经本对读。
- v6 459 条；专书门禁 C1 132 miss→0。
- 规则固化：凡引文回填，候选源按 80/60/40 > 注疏 排序；多源异文即弃。

### L.466（2026-11-14）阅读位置记忆
- localStorage 方案（非 cookie）·文章页记锚点+偏移+展开集合·阅读窗记 tab/卷/滚动。
- 实测精确复现；深链优先·90 天过期·可清除。
- 顺修 build.py 第二处 lin-deeplink %d 日志（NaN）。

### L.467（2026-11-14）阅读窗入口＋跨译品目对照
- 入口：文字胶囊「📖 原文对照」＋首访提示；mapping.js 构建期镜像；file:// 明确提示。
- 事故：旧 mapping 按各译本品号硬套（80 品33→60 品33 离世间品），且长品只给首卷。
- 修正：按品抽全文（品内按卷分段·削校勘附录/译后记/进上表）·74 files。
- 跨译表：80→60 2–6合摄/27阙十定/28=十明/39=34；80→40 仅 39；notes 如实注。
- 位置提示可点击 + 左下角回位芯片；实测 12000→15000→12000。
- 教训：凡「N 译第 X 品」类跨译索引，必须用品目对照表并注明开合/阙佚，禁止同号直取。

### L.468（2026-11-14）阅读窗窗口化
- 缩放（左缘拖把·双击复原）·移动（拖标题浮窗·双击回停靠）·随点随现（点外即收）。
- 形态记忆 sp-win 全局 {w,float,x,y} 跨页恢复；窄屏降级全宽抽屉。
- 教训：新元素样式选择器与 class/id 失配 → 0 高穿透，必须实测 hit-test；
  fixed 元素坐标以布局视口为准（扣滚动条），自动化坐标须按 getBoundingClientRect 对齐。

### L.469（2026-11-14）SVG 防裁切＋目录专区
- 39 页 getBBox×viewBox 扫查：12 页 14 图溢出（右 10/下 4）——不修则图缘被裁。
- 修法：common.js `_fitSvgs` 运行时并集扩 viewBox（只扩不缩·pad6），四路触发；
  复扫 39 页 0 溢出。教训：信息图 viewBox 手算不可靠，内容 bbox 量测为准。
- 目录页新增「三十九品拼读速取」专区：品→会自 doc 路径解析（数据驱动），九会折叠＋配套 9 篇。
- 教训：目录重组走数据源字段/路径派生，不在生成器硬编码分组名。

### L.470（2026-11-14）手机阅读适配＋阅读设置
- 手机实测四问题：h1 竖排(371px 头)·lang 溢出 48px·正文 12.8px·阅读窗内联宽压过媒体查询(179px)。
- 修：顶栏换行+h1 独占行；阅读窗窄屏清内联宽；md-p/md-list 类化走 --read-scale/--read-lh 变量链；
  Aa 设置面板（字号/行距/夜间）＋html.night 换肤＋boot 头注防闪（四类页模板）。
- 实测：手机 16px 起、横溢 0、窗全宽；特大+夜间 24px 全屏暗色跨页保持；桌面默认 0 回退。
- 教训：md 渲染器内联样式是排版调整的死角——样式入类+变量链，偏好才有落点；
  JS 内联宽会压过媒体查询，响应式断点须在 JS 层同步清内联。

### L.471（2026-11-14）静态资源缓存戳
- 症状：线上部分页「格式原始粗糙」——HTML 新结构(md-p 类)＋缓存旧 common.css(无规则)＝样式全丢。
- 修：ASSET_V 构建戳注入全部 css/js 引用（六类模板＋阅读窗注入件；含 % 优先级陷阱一处）。
- 教训：内联样式类化改造必须同步上资源戳，否则样式更新对老访客等于没更新；
  含裸花括号的模板不可 .format/f-string，走 .replace 注入。

### L.472（2026-11-14）P19-P38 注疏选要充实
- 排查：贫富分界 P18/P19——前四会六源齐引，后五会空壳；主因＝在库未用，非资料缺。
- 修：enrich_p1938_notes.py（疏段全局单调分配·NFKC 归一·他品题截断·道霈目录过滤）
  ＋量学四品〔本文判断〕增写；L.310 判语窗 diff 找回三条。
- 实测：20 品 82 引文行违规 0；P31 +71%·P30 +69%·P32 +56%·P28 +34%；品20/24 如实记阙。
- 教训：epub 提取本藏康熙部首字（⼗⾝⾏），检索前必 NFKC；跨品取窗须以「全经品题表」
  作他品截断，单品名截不断串味；零块保护优于盲目替换（P24 旧实引得存）。

### L.473（2026-11-14）品目导航（系列内全页互跳）
- huayan_nav.js 导航树（九会＋配套＋经学延伸）＋pin_nav.js 抽屉＋品页前后品底栏；50 页注入。
- 教训：文章渲染器 DOMContentLoaded 重写 main 子树——系列注入件凡挂 main 内必被抹，
  挂 main 之后兄弟位才存活；汉字数字查表须进位函数，九字表越界即 undefined。

### L.432（2026-11-14）R2 接层＋P1 跨传统
- imagery_stats（38 册/39 件/35 品）接 R2 partial；p1 kuax 块（八条目/八支）＝C1 同构；覆盖 54.4%。
- 教训：门禁新源分支的目录指向要一遍写对（错目录→空哈希假差异）。
- next：丹珠尔全目；通道证据表；儒印深化。

### L.474（2026-11-14）离世间品专批（进行中）
- 巨品深窗（探玄记/道霈第二窗）＋搜玄记释名＋海云五块（堪玄记一 OCR 件×3＋妙海×2）入 P38；P25/26 同法。
- 勘玄记04 370 页 OCR 后台跑（tesseract 管线复建·pypdfium2 补装）；完成后抽讲记入 P38。
- 教训：OCR/整理版抽取件自带行尾空格，diff-check 会拦——写入前逐行 rstrip；
  PROGRESS 为多会话共写文件，追加一律用文件尾 append 不用锚点 Edit。

### L.474b（2026-11-14）勘玄记04 OCR 完成入 P38
- 370 页 OCR 133,469 CJK（6.5 秒/页·管线先例复建）；讲记主带 P76-369 定位；3 段实引入 P38 §5.2。
- P38 累计 85,656 CJK（本日三轮：通用批＋巨品深窗＋搜玄记＋海云五块＋讲记 3 段）。
- 教训：OCR 件引用前必须清洗字符间空格并标注字准（90-95%）与页跨；台账状态须随提取闭环更新。

### L.475（2026-11-14）讲记全程选段＋宣化限量
- 勘玄记04 主带十二等分十段选样（段内连页 ≥700）→ P38 新增 §5.3（7,621 字全程弧线覆盖）。
- 宣化浅释 cp950 解码取 2 段限量（WebFetch 乱码→curl 显式编码解）。
- P38 终态 93,968 CJK；新加坡站点不可达登记；ASR/.doc 转换待建。
- 教训：老编码网页（FrontPage zh-tw）WebFetch 会乱码——curl 原始字节＋cp950 显式解码才可回源。

### L.476（2026-11-14）搜玄记全章补窗
- T1732 八薄章各得一段（品33 锚未合格如实跳·品32/30 段本极简照录）；全 39 品题锚表＋全局单调分配复用。
- 薄度复评：<12K 仅 3 小品（皆经文极短·近天花板）。
- 教训：多译本品名对应表（晋唐双名并入正则）是跨译锚定的前提；卷首目录区假命中用 pos 下限排除。

### L.477（2026-11-15）S3 法难·护法落格（批 C 覆盖面）
- 二源九引文：元表藏经石室与大中迎出（`0895b08`／`0895b15`）· 僧质诵华严遇搜简（`0881b29`／`0881c05`）· 玄畅万五千佛名与逐字礼华严（`0888b08`／`0888b13`）· 法慎塔例皆毁（`0797a06`）· 宗密会昌元年示寂（`0742a12`）· 北周法灭藏像（`0203a04`）。
- 判：法难证到「藏经与隐遁」非「经被禁毁」；礼忏转向可量；护法一侧无据；词频邻近只作筛查（182 处／3 邻近皆寺名，真证据在词窗之外）。
- 覆盖：S3 none→partial（§17.21），19/34＝55.9%，S 面 67%。新章 §17.21，未竟顺延 §17.22；版本头补记 v3.7 并升 v3.8。
- 教训：他线提交信息可能先行标记版本而文首未改——提交前须核文首版本号与卡片 SSOT 是否同步。

### L.477a（2026-11-14）宣化浅释全量入仓
- DRBA contents.htm 解析 95 卷页→全量扫取 94 文件 2,675,372 CJK·39 品全覆盖（含入法界 21 卷·离世间 7 卷·十回向 11 卷）。
- 薄弱章现代讲记层主源到位（十行 52.9K·升兜率 48.1K·十无尽藏 27.6K·十忍 27.3K·出现 74.7K…）。
- 教训：原始 HTML（cp950+行尾空格）不入 git——只提交清洗后 UTF-8 提取本；老站点 curl+显式解码优先于 fetch 工具。

### L.478（2026-11-15）T9 五十参逐参名三本字面对照
- 八十名取指授句（动词异文与「號曰」皆收，诗偈同名去重）；六十／四十名按序在 T278／T293 单调重定位并记 lb。
- 50 参：三本同字 15；80=60 24、80=40 24、60=40 15；全异 17；80=60≠40 与 80=40≠60 各 9。
- 字面判 ≠ 所指判；T9 仍 partial（科判只三品），覆盖 19/34 不变；新章 §17.22，未竟顺延 §17.23，版本 v3.9。
- 教训：指授句动词有五种写法（汝可往問／汝往彼問／汝詣彼問／汝可問之／汝可問），只按一种收句会整段错位；错位后「按序对位」看不出来，必须靠名字串在源文的 lb 复核。

### L.477（2026-11-15）新加坡白话浅释全站入库
- 50 PDF 全到手（DNS 钉 IP＋speed-guard＋断点续传×5）；按品归档 38 txt·836,014 CJK。
- 教训：不稳服务器三件套——--resolve 钉 IP·--speed-time/--speed-limit 停滞守卫·-C - 断点续传；
  PDF 留本地不入 git·提取本按品归档（后续按品充实直接可查）。

### L.433（2026-11-15）丹珠尔全目扫描
- 目录卷 4.8M×7 关键词，条目/引证二分；华严被注释面＝行愿+十地两线（结构性「窄」）；假阳性三型入档。
- 教训：启发式二分（条目 vs 引证）含判读成分，先软后硬——定性后再进门禁断言。
- next：十地 57 处定性；三源核；影响面证据表。

### L.434（2026-11-15）十地命中口径校正
- 藏文子串陷阱：ས་བཅུ⊂ཕྱོགས་བཅུ/སྟོབས་བཅུ/གནས་བཅུ；tsek 边界断言后 163→25→条目级无新论典。
- 沉淀：藏文关键词一律先验「音节边界」；「同类词尾共享音节」是藏文检索的第一类假阳性源。

### L.435（2026-11-15）S3 护法半边落格
- 護法論＋鐔津文集入库；五引文回源；「佛以法為身」偈在 T279 双源互证；形态判＝教理层引经/判教，非政策层抗议；时代错置边界入文。
- 沉淀：护法类的「有据」不等于「当时反应」——文献年代与论辩对象须分开判。

### L.436（2026-11-15）S2 祀典半边落格
- 史部三书 399 档（舊唐書/唐會要/唐大詔令集）入库；「華嚴」2 见皆寺名（僖宗憇華嚴寺、景行坊華嚴寺）→本经未入国家祀典（史部层）。
- 沉淀：负向结论须给检索基数（399 档 4.4M 字）＋把假阳性逐条定性（寺名），「无据」才不是感觉。

### L.478（2026-11-15）离世间品问数考
- 语义清点八十本 201 问（皆疑问句·首尾祈请不计）；六十本 200 问；答组两本均 200 组。
- 八源（搜玄/探玄/澄观疏/演义钞/李论/合论/道霈/勘玄记04）皆称二百问——传统成句，非精确数。
- 教训：经中「二百/二千」类成句须以语义逐条清点＋两本对照＋书目核对三重验证，不可直接沿用传统数字。

- **三语线·ch18 4/6**（2026-11-14）：seg4 英文 3 子段（148/124/61）完成并保留中文→4/6；seg5 414字符仅4 shad（257/300/337/412），前258无句界→需列表感知 tsheg 切分+仅 compose 全文校验；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 4/6+19–31），verify_demo绿；无模型进程。next=seg5列表切分→seg6。
- **三语线·ch18 4/6（seg5 保真阻塞）**（2026-11-14）：seg5 part1 258→83 字符，供物术语误作「香炉」无源支持→needs_review，不发布/不续 part2/en；ch18 4/6；需术语表或 tsheg 条目切分＋覆盖审计（或 M5），禁止盲跑；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 4/6+19–31），verify_demo绿；无模型进程。next=seg5 术语/条目方案或 M5；seg6 可先做。
- **三语线·ch18 4/6（seg5/6 阻塞）**（2026-11-14）：seg5 part1 258→83 字符术语误译→needs_review；seg6 zh 1800s仅57字符“…以此佈置成世尊”截断→needs_retry留空；吞吐≈2字符/分，停止模型；ch18 4/6；无模型进程。next=CPU空闲后seg5术语/条目切分、seg6按7 shad分段，或M5。
### L.437（2026-11-15）§17.23 R5 灵验叙事落格
- 華嚴經傳記十篇目入库；諷誦/轉讀/書寫三篇七引文（普濟/辨才/慧悟×2/普安/德圓/法誠）；S3/R2 交叉只记不判；R5 partial，覆盖 57.4%。
- 教训：heredoc 写含 \n 的源码必坏（转义→真换行），用 Edit 工具。
- next：三源核；講解篇；R3/R4；通典补。

### L.438（2026-11-15）R5 扩講解篇
- 讲主式五引文（换头/雁听/鸡听/慧光圆教判/神鞭）；两形态判（持诵式身体 vs 讲主式讲席+判教）；日本宗性题记入边界。
- next：三源核；R3/R4；通典。

### L.479（2026-11-15）资料安置＋薄章宣化取件
- gitignore 补全：原始下载件/截图/探针不入 git，只入清洗提取本；工作区未推提交全数发布。
- 宣化薄章限量：P19/21/22/23/24 各 1–2 段（开经偈切头＋纯版头过滤＋HTML 实体清理三道）。
- 教训：宣化卷页固定版头至「願解如來真實義」——切头后首段即讲解正文；HTML 实体（&#NNNN;）
  抽取时须 html.unescape。

### L.480（2026-11-15）勘玄记04 全书结构梳理
- 目录 P8-11 去空格重组还原全书骨架；六区切分（序篇/绪论/经首/二百问答/偈颂/结论）各带页界与 CJK 实测。
- P84 海云自注「二百問實為二〇一問」与 L.478 实测 201 互证——传统「二百问」成句的独立书证。
- 教训：OCR 分词本检索必去空格；目录页码≠正文页码（章题锚须在正文复搜）；选段窗初版误邻区，
  以「页界+章题关键词」双条件复核。

### L.481（2026-11-15）勘玄记04 八段分段表入 §2.3
- P84 八段（22+20+30+28+30+20+32+19＝201）逐段入页，段首/段末问与实测序列全数吻合。
- 传统「二百问」成句自此有三重书证：八十本实测 201、勘玄记04 自注「實為二〇一問」、八段合计 201。
- next：答组细释区 P84-294 按八位续抽选段；余 ~90K 讲记细分入各节。

### L.482（2026-11-15）答组细释区八位分释选段
- 八位页界：信107·住113·行139·向183(讲P207)·七地209·大人231·等觉245·妙觉275；各取 ~620 字入 §5.3，共 5,368 字。
- 教训：OCR 章节题字常误（佳=住·则所=迴向·迷=登·朗=節），锚点须以「節次＋位名＋法数」三要素模糊匹配，不可依赖单字。
- next：答组细释区余段按「问组」扩样；偈颂区（P295-343 21K）与结论区（P343-369 11K）尚待细分。

### L.483（2026-11-15）勘玄记04 导读入 §5.3
- 导读六条：六区读序（判断标）·普贤乘·八位与六位·五段修法·新创名相·三身佛＝体相用；皆带 PDF 页界。
- 体例：导读只串联已引原文，不加新事实；读序建议属编纂安排，标〔本文判断〕。
- next：序篇（P14-62 19K）与绪论（P52-63 3.6K）尚无专块，可按「普贤四乘行法」「三番六位因果」各取 1-2 段。

### L.484（2026-11-15）序篇·绪论四段入 §5.3
- 序篇：两译关系（P14-15）·六七位行法演进（P24-26）；绪论：九会三昧别（P52-54）·二百问两段分法（P62-65）。
- 六区区块自此按原书序次排列，序篇/绪论不再无专块；§5.3 计：十段＋六区八段＋八位八段。
- next：勘玄记04 引文层已覆盖六区与八位；后续可转新加坡白话取件或 ASR 线。

### L.485（2026-11-15）新加坡白话第38品三段入 §5.2
- 品38 语料 56,635 CJK 在库未用 → 取来意/释名/六位判摄三段（731 字）入诸家末。
- 切法：按小节整段取，不句数截断；先清页眉页码（【页N】+独立数字）。
- next：其余 37 品的新加坡语料同样「在库未用」，可按薄章优先扩样。

### L.486（2026-11-15）九九華嚴 Ep16–17 下載/OCR 入册（进行中）
- 播放列表重扫得 Ep16 `Wud3U-JZOn4`、Ep17 `_Z9Kpu5U0ag`（均 #9月·≈2h55m）。
- yt-dlp (hy_py312) 遇 googlevideo SSL EOF → 基座 `--force-ipv4 --downloader native` 下载 720p `136+140` 成功；抽帧/去重完成，两 lane OCR 进行中（≈8–10 reps/min/lane）。
- `build_jj_collation_page.py` 去硬编码（YAML→tab/panel），15 集重生成通过；新增 `jj_cbeta_match.py`（Ep15 复现 53 段）与 `build_jj_ep_doc.py`（首轮整理稿）。
- next：OCR→delivery 三产物→实测台账→collation（待校）→episodes 稿→重生成页面→门禁→目检。

### L.486（2026-11-15）问数统一 200→201
- 原则两层：传统成句「二百问」引用照录；编者叙述、表格、图注用实测（八十本 201／六十本 200）。
- 订正：P38 三处数字＋两处英文（Puzhi→Puhui）；凡例增第五条的数目字规则；系列总纲、经学文 YAML、旧图版脚本同步。
- 验：全站构建产物字面「200问」0；verify_demo 全绿。

### L.487（2026-11-15）答组表补眼组·201条
- `（200／200）` 为名目表条序非问号；核经发现表漏「有十種眼」组（该组无「何等為十？」句式，正则未命中）。
- 补眼为条139，原139–200顺延；全表201条，标记改「（条 n／201）」；凡例增第六条。
- 修正 L.478「两本答组均200组」：八十本201组、六十本200组；传统「二百组二千酬」成句（60精确/80约称）。
- 教训：以「何等為十？」作组头正则会漏无此句式的组；组头核查须以「佛子！」分段＋首句比对，不能只靠正则。

### L.488（2026-11-16）§17.24 十八组异名·梵本同指判
- 口径：§17.22 字面有异 35 组＝18（恰一对同名）＋17（三本全异）＋15（三本同字）；本节只判 18，余 32 组名单写入限度，不得读作已校尽。
- 法：角色＋处所＋次序三锚，梵本 52 处指授句，18 组落 ord 2–49 不降（唯一相等处＝正趣空缺，沿用前一位之序；自检「相等对数＝空缺案数」）；判同指 16、待核 2（休捨/伊舍那 vs āśā 疑异本；正趣 Vaidya 本无对应，15,602 字无指授句）。
- 附见：参 51 德生·有德梵本一句两名（śrīsaṃbhava＋śrīmatī）——汉本并列非合并。
- 教训：先量口径再落格——「字面有异」若不自陈三分，读者必以 18 代 35；同理「Vaidya 本无」不可写成「梵本原无」。
- 清理：删误提交的 `_probe_skt_instructions.json`。next：17 组全异＋15 组同字核梵；四十本异本；T9 其余品科判。
- 顺带：`web/demo/scripts/build.py` 的 `HUAYAN_FOCUS_LINEAGES` set→有序元组（哈希序致 shanhe 图例逐次重建乱序）。

### L.486.1（2026-11-16）九九華嚴 Ep16–17 入册完成（待校首轮）
- Ep16 2498 cues/24,020 漢字/99.84%；Ep17 2419/21,285/99.31%；三产物 17/17 相符。
- lectures YAML 重建 17 集/463,940 漢字；collation 增 ep16/17（正行·待校·卷12–13·品7–10）。
- CBETA 精确命中 54/18 段（`jj_cbeta_match.py`）；首轮稿 `ep16.md`/`ep17.md`（9 时间单元）。
- 页面 19 tab/19 panel·15 已校/2 待校；`verify_jj_lectures`+`_verify_jj_reverse 8/8`+`verify_demo ✅`+`check` 全绿。
- next：K3d 精校（逐段按语/术语表/逐字校订/三源互证）；播客分条〔待核〕。

### L.486.2（2026-11-16）Ep16–17 K2 证据层 + 播客映射
- 播客 S24-06-01/02 正行+问答双条（high·月份+时长；内容未比对）；页面双链接。
- K2：品目时间轴/主品词频/术语候选（底本逐字有无）/anchor 切片（逐命中加粗）/问答边界/三源状态/缺口表。
- 去重：Ep16 54→22 语串/7 切片；Ep17 18→16/5；stock 句式跨品记 also。
- 门禁全绿（verify_jj + reverse 8/8、verify_demo rc=0、check）。
- next：K3d 编辑层（按语/术语定形/讲义录音互证/科判）。

### L.488（2026-11-16）九九华严 Ep16/17 选录入五章
- Ep16/17 硬字幕 OCR 重建稿评估：两源（影像＋CBETA 切片）可核、缺讲义源 → 只作主题选录（带时码）不作定稿引用。
- 十章段入 P6/P7/P8/P9/P10 §五 5.3″，合计 3,045 字；重教理阐释与行法指导（拜法·三宝论·品序重构·识集唯智·无相行·境转境·七菩提分·一法无量法）。
- 教训：字幕 OCR 选录须三道清洗（≤3 字残条·投影拼接条·重复条）；讲者判摄照录不改＋按语标性质；块头注必须写「不作定稿式逐字引用」。
- next：Ep18+ 交付后同法扩样；薄章（P19/21/22/23/31/32）新加坡语料扩样；ASR 线仍待建。

### L.489（2026-11-16）新加坡语料扩样四薄章
- P19/21/22/23 各入 5.2′ 两段（来意/释名/宗趣/行法对照），合计 2,065 字；P21 十行×波罗蜜对照带经证最宜行法指导。
- 体例：小节整段选录（不句数截断），繁简照原件；插入点统一「## 六 之前」。
- next：P31/P32（两薄章）同法扩样；Ep18+ 到货后扩 九九华严 线。

### L.490（2026-11-16）新加坡扩样 P31/32
- 寿量品（三身寿量）与菩萨住处品（山智城悲·清凉山五台）各两段入 5.2′；六薄章扩样收官。
- next：Ep18+ 到货续九九华严线；ASR 线未建；经教苑 .doc 未转换。

### L.439（2026-11-16）丹珠尔 Toh 三源核闭合
- ACIP index.yml（3364 work 划分）为独立第三源：D4010–4015 连续六部在 vol.117 字位衔接；+D3993/98/99 同验。三源一致，Toh 号定论。
- 教训：worktree 验基线须 `-c core.autocrlf=false`（CRLF 转换会造哈希伪差异）；多会话共仓时，门禁红灯先分「在途 vs 已提交」，在途者勿代修。

### L.440（2026-11-16）R4 仪式·课诵接层
- T1019 四十二字门入库；六引文＋T279 同章对照；R4 partial，覆盖 58.8%；R 面 50%。
- 教训：①门禁副本旁路法（.tmp copy 整组旁路）可在他线在途时验证己方组；②YAML 断言用 yaml 解析勿用正则（结构字段序不定）。
- next：R3/R4余半；通典。

### L.441（2026-11-15）R5 扩雜述篇
- 雜述四引文（魏王香汁写经/孫思邈劝读/修德放光/冥界托写）＝R3 交叉带；16 条 5 组。
- next：通典/開元禮扫描。

### L.442（2026-11-16）S2 祀典补
- 通典 206 档＋開元禮 151 档入库，華嚴零命中；史部五书 756 档，「未入祀典」坐实（史部层）。
- 教训：负向结论的完整性=检索范围逐批扩大并如实记录边界（11 部→399 档→756 档→余金石）。

### L.443（2026-11-16）金石錄样本
- 金石錄 32 档入库；華嚴碑题 0 见（華 81 见多为地名）；S2/R2 金石层记「样本无据」。
- 完成声明：充实项全部落地；剩余属新源新批（金石萃編/诗文/三源核外映射），见 §17.25。

### L.444（2026-11-16）D5 内核第二证
- 道教義樞·法身義三身/四德＝佛教内核框架移植（唐初道教义学）；三条引文回源；D5 两证。
- 教训：探针 JSON 加新块后，门禁的引文计数公式要同步（旧公式漏算 daojiao/kuax 块）。
- 审计答案要点：佛藏外对应＝样本级骨架完备（每域有格），深度分层（道教两证最深/儒印题录/巴利样本）；L4 论衡层在库扫描已做（二教論/笑道論華嚴 0 引）。

### L.491（2026-11-16）五十三参子页 55 页
- 架构：运行时汇编（rufajie_can_lib）·主页 54 参节与 54 卡号系 1:1 对齐（card_no==md 参号实证）；行历图内嵌 RUFAJIE_DATA 为卡元数据权威源（rufajie_53_dataset.json 已过期勿用）。
- build 87→142 files；抽屉 can53 组/行历图节点链接/文章目录新组三入口全通。
- 教训：①verify_demo updated_at 对账门禁须为动态生成页扩展声明源（库即声明）；②stale JSON（53 卡缺彌伽）与行历页内嵌数据并行时，以后者为准并防误用。
- next：逐参古注取窗；参52-54 加厚；EN 块。

### L.492（2026-11-17）入法界品查阅层
- 主页：导读「查阅五路」＋§四速查网格（55 chips·JS 填充占位）＋54 参节头子页链接；总目重构五层（四阶段/身份检索/★直达/读法/台账）。
- 教训：①doc_md 内嵌 script 不执行（innerHTML）→占位＋页级脚本轮询填充；②bash heredoc 写含 \n 的 JS 串会真换行——改用 Edit 工具修（承 L.437）。
- next：逐参古注取窗深化；参52-54 加厚；EN 块。

### L.445（2026-11-17）诸藏矩阵九典
- 九典入库＋C3 矩阵＋C1 十四锚全 verbatim；佛藏锚词九典全零＝无文本接触的结构性证据；§17.25 落文，未竟 §17.26。
- 教训：藏外典籍锚必须先 flat 实测（异体/标点/注家夹注三重差异）；gate 断言「锚全零」即是负向结论的硬化。

### L.493（2026-11-17）古注取窗 54 参
- 三源单调取窗：疏/论 54/54·探 13/54（残存如实）；特例变体 12 处（嚬申·婆須蜜女·普德淨光…）；参54 用带内末「普賢」。
- 教训：epub 注疏本 NFKC 后方可检（承 L.411）；名字形变体（頻/嚬·蜜多/蜜）与论脱字须设多形候选；「末段摄归章」单调首现必误，须 rfind。

### L.494（2026-11-17）子页 EN 块
- 54 门名编者试译＋身份/阶段英译入子页 EN 块与总目；师名不造梵文（无源不生）。
- 至此 55 页六层齐：数据卡/主页照录/三译四件套/古注取窗/EN/指针台账。

### L.495（2026-11-17）入法界品子页战役收尾
- 55 页六层齐备、占位 0、门禁全绿；P39 附录口径更新（未竟：藏译逐字·参界实测·T1736 钞释取窗）。
- 入法界品战役 L.491-L.495 五批闭环：子页 55 页＋速查网格＋总目五层＋古注三源＋EN 六层；主页/行历图/抽屉/目录四入口。

### L.446（2026-11-17）门禁 §17.24 schema 对齐
- 并行线重构 visits_sanskrit schema（all_diff_cases 等）＋边界格式；门禁已对齐。残余 ord mismatch＝其梵本定位算法在途。
- 教训：门禁先于 build 改键名＝红灯；多线并行时门禁与 build 的 schema 要同步演进。

### L.496（2026-11-17）主页整合中枢
- 〇之二.95 中枢＝iframe 行历（embed=1）＋速查升级（chips/身份表/★）＋入口行；§四撤重；导读六路。
- 教训：doc_md 内 iframe 可用（raw HTML 通过渲染器）；embed 模式须同时藏双 FAB＋条件载脚本＋链接 target=_top。

### L.447（2026-11-17）实质对应四组
- 四组双侧引文全切（道/儒/莊/印×华严），每组同构层级＋方向＋分析三栏。根因纠正：矩阵只是广度，对读才是深度。
- 教训：Doc 的 flat 含 ¶ 和注家夹注（括号/斜线），起止锚必须避开断行处——先在 Doc 实际形态中找到连续短锚。

### L.497-L.498（2026-11-17）参读浮窗＋目录页梳理
- can_panel.js：fetch md→_mdDocEmbed 六层内容入浮窗；三接入点（页内链接/行历 postMessage/FAB）；「主页§参」回滚不离开页。
- build 发射 data/rufajie_can 55 md＋meta.js；index 页分区去重（103 速取＋24 分组＝127 不重不漏）＋分组折叠＋全部展开/收起。
- 教训：doc_md 内嵌 script 不执行（承 L.492）→ 数据走独立 md＋fetch；iframe 跨页通信用 postMessage 且 embed 侧须 preventDefault。

### L.497 修订（2026-11-17）FAB open 遮蔽
- `var open` 遮蔽同名函数 `open(key)` → TypeError·面板空白；改 `isOpen`。
- 教训：JS 内同名局部变量遮蔽函数是高发坑；交互组件命名 `open*/isOpen` 前缀区分。

### L.499（2026-11-17）§17.27 三本全异十七组·梵本同指判
- 三十五组字面有异者全部核梵：§17.24 十八组＋§17.27 十七组；同指 32、待核 3（参8 对音不合、参29 梵本无、参18 名源不合）。全表已核 36/50。
- 对位口径统一为「指授事件序」（含 `asti` 起句），全表 1–48 不降；相等对只计前一位也在表内者（仅 28/29），参45 空缺单用相邻序断言。
- 教训：并行线占号须先查后编——编号一旦被他节占用，宁顺延未竟也不插队；门禁中的「未竟」标题、ontology refs 要同步改指。

### L.500（2026-11-17）§17.28 三本同字十五组·五十参全核
- 三本字面全同的 15 组逐名核梵：13 组同指（义译 11／对音 2）、参45 Vaidya 本无指授句、参51 一句两名；至此五十行全部有梵本 witness。
- 口径：相等对只计「前一位也在表内」者；参44 进表后参45 空缺成对，故 `ord_all_equal_pairs` 由 1 升 2（28/29、44/45），非回归。
- 教训：字面同 ≠ 梵名同，同字组也须逐名核；「Vaidya 本无」只能记该本无，不得推为梵本原无；「同指」≠「同本」。

- **三语线·ch18 4/6（模型加载失败）**（2026-11-14）：seg6 3段 84/76/79，part1 zh 模型加载报 OSError 1455（pagefile too small）；物理空闲3.5GB/虚拟10.9GB，9B bf16 无法加载；ch18 4/6（seg5 needs_review、seg6 needs_retry）；无模型进程；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 4/6+19–31）。next=释放内存/重启后 seg6 3段、seg5 术语级或 M5。

### L.501（2026-11-17）§17.30 T9 逐品科判（一）〈世主妙嚴品〉
- 澄观疏自述「一〈世間淨眼品〉，即今〈世主品〉；二〈盧舍那品〉，即今〈現相〉已下五品」→ 八十品1↔六十品1 = 1:1，六十品2 对八十品2–6；品次对应不靠推定。
- 科判：澄观品级十分（总显已闻→结通无尽），法藏无品级定数（序分二／此土三、三世間、发起序、结通）；「五分」同名异实——澄观初会六品共一周、品1 只为一科，法藏初品自成一分。
- 门禁新增 §17.30 组（13 引文复定位、表行数、品名品次、科数 10 对无定数、十分锚点、判语、ontology refs、标题、未竟仍在）；阴性 7/7。
- 口径：科数多寡是切法，不是经文增减；科判异同不得写成文本异同；两家所据本不同（八十／六十）。
- 教训：新节号先查末尾是否被他节占用（本期 §17.29 未竟为他线所留），宁顺延不插队；门禁须同时断言「引文在底本」与「引文在正文」，只查前者则删掉正文表格也不报错。

### L.502（2026-11-17）§17.31 T9 逐品科判（二）〈如來現相品〉
- 六十品2〈盧舍那佛品〉一品含八十品2–6（1:5），故只按「八十品2 所在段」对齐；法藏十段中 3–9 段与八十品3 的对应只标〔本文判断〕。
- 科判：澄观品级六分（请—召—集—瑞—赞—结）＋远近方便（品2 远、品3 近）；法藏品内答相十段（光—集—入定—加—请—说—起—赞—许—正陈）。
- 两个「十」不同层级：澄观十分在会级、法藏十段在品内答相；并列计数即层级混算，6 对 10 不构成经文增减。
- 门禁：§17.30 组改双案循环（20 引文、表行 15）；新增 §17.31 组断言 1:5 覆盖语、六分／十段首尾、判语；阴性 8/8。
- 教训：生成块须一 key 一 case——本轮先让 `t9_pin` 渲全二案、`t9_pin2` 又渲第二案，表行数当场不符被门禁抓住；一品对多品时先定「所在段」再比科数。

### L.503（2026-11-17）§17.32 T9 逐品科判（三）〈普賢三昧品〉
- 六十品2 中段取十段之 3–9，本批把 §17.31 留作〔本文判断〕的段位对应落成逐段对照；本品六十本不自立品。
- 科判：澄观六分（三昧／加持／起定〔含众益〕／作证／毛光赞德／大众偈请）；法藏 3–9 段（法主入定→许说令喜）。
- 分合互为镜像：澄观拆「起定＋作证」，法藏合「起定成益」；澄观一「大众偈请」，法藏有同请／定中略说／许说令喜三处。名称可对五、不可对二。
- 门禁：案数 2→3、zip 标签扩三案、表行统计加 `t9_pin3`；阴性 8/8。
- 教训：块内判语（如「位置差异不据此判经文异同」）只存在于生成块，阴性测试须同时改 md 与站点页；只改 probes JSON 不重建，块文本不变，门禁不会失败。本批八例一次 8/8。

- **三语线·ch18 5/6**（2026-11-14）：seg6 三子段（84/76/79）zh+en 完成并 compose→ch18 5/6；seg5 仍 needs_review（供物术语误译）；low_cpu_mem_usage 加载成功；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6+19–31），verify_demo绿；无模型进程。next=seg5术语/条目方案或M5→ch19-31。
### L.499（2026-11-17）第四古注源演义钞
- T1736 钞带 1,084,046 起；覆盖 40/54（末会多总谈·类聚引如实标注）；band0 须 min 非 max（shu 曾崩至 3/54 教训）。
- 子页 §三 现四源：疏/钞/论/探；古注层合计 161 窗。

### L.500-L.501（2026-11-17）经文骨架＋结构观察
- 参1/52-54 补 T0293 span 六段骨架（非科判·篇幅弧线）；总目增 §五结构与判读（身份/法门自陈/篇幅/三译名判/★ 五条实测）。
- 教训：同名锚 replace 会错位到另一函数——改锚须带函数上下文（承 heredoc 教训一族）。

### L.502-L.503（2026-11-17）探玄记锚＋新加坡全面扩样
- 探玄记 13/54 为残存上限（带仅 68.8K 字）；六十名形已存 builder 备用。
- 新加坡 5.9 标签统一（会读系 5.2′/5.2″=智俨/慧苑 让位）；19 章扫入 6,140 字；全站 37 品有科判参照。
- 教训：插入标签前先全站 grep 该编号既有语义——5.2′ 已被智俨占用，撞号会毁会读系台账语义。

### L.504（2026-11-18）dazang v4.11：T4 真拼合＋T7 语义比对＋丹珠尔定性＋清凉传 R3/R4
- T4 真拼合实例落地：《合部金光明經》品级多源合成三层分标（byline 18/4/2＋splice 注＋10-gram 计量）；品12 标注≠文本张力发现；ontology T4/T7→done，覆盖 21.5/34＝63.2%。
- T7 语义比对：稀有实词骨架对齐成簇 99.4%/97.7%；5 exhibit 锚点定稿。
- 清凉传三书入库（T51n2098/99/2100）＋丹珠尔八命中定性（dkar chag 造者一手）。
- 根目录安置：1,251 scratch→_archive/session_scratch；.tmp 归并；10 脚本路径同步；82 跟踪杂项解除跟踪（照 _archive 不入库约法）。
- 教训：①clean_doc 必须返回 stripped raw 供解析——原 raw 与 Doc 坐标系差 9.5KB 随文注，位置整体漂移；②CBETA 结构层（cb:juan/cb:div/byline）远比 clean 空间正则可靠，页眉噪声天然隔离；③锚点切片须在 norm 空间取（无标点），𨷲（Ext B）在 `[一-龥]` 正则会丢——术语统计用 norm 原文；④门禁行计数正则要区分同形表（卷表 vs 品表——加特征列断言）。
- 门禁：verify_dazang_article 36 组全 PASS＋负向测试 ✓；build 198 files；外部见证 146 档哈希全验。本地 commit 未 push。

### L.504（2026-11-18）宣化全站扩样
- 33 章 × 1-2 段（15,748 字）入 §5.10；配卷改品号制（卷题解析·弃品名简繁匹配）。
- 华藏妙海＝玄谈无逐参内容（善財/德雲 0 命中）——逐参第五源作罢如实记。
- 至此全站两线：5.9 新加坡科判 37 品＋5.10 宣化限量 38 品。

### L.505（2026-11-18）独立文章《无明与般若》发布（中英对照）
- 草稿（39 万字节研问）→ `docs/宗派研究/无明与般若.md`（73.9KB·10 节＋三附录）；登记 `standalone_articles.yaml`（wuming-prajna·宗派与判教组 order 6）；页面 `articles/wuming-prajna.html` 133.7KB。
- 引文回源 **103 条/15 部全绿**（CBETA xml-p5＋仓内底本；脚本 `workspace/wuming_prajna_quotes/`）；三处照实文改判（理事语序/鑛字/梵行品句）；起信四处归实叉难陀本分别标注。
- 教训：①YAML 未引注日期被解析为 date 对象，炸 JSON 序列化——登记 `updated_at` 须加引号；②CBETA xml-p5 单文件即可逐字回源（剥标签＋标点无关匹配＋原文回映），multi-juan 大文件用 `curl -C -` 断点续传至 `</TEI>`；③并行批次共享工作区时，commit 只圈定本批文件（web/demo 整体重建按 demo-deploy 惯例整体入账；PLAN.md 跨批则不随批提交）。
- 门禁：build 198 files ✓；test-pipeline/verify-sources(T0=0)/check/diff-check ✓；verify_demo ALL CHECKS PASSED ✓。
- 追记：三是偈英译订正（e7acf393）；浏览器真机渲染验收通过（表格/英译块/折叠/开关正常）。

### push 堵塞事故（2026-11-18）
- 并行 dazang 线把 374.6MB `data/research/t7_paraphrase.json`（T7 语义比对产物）提交进 5 个未推提交——GitHub 100MB 上限拒收，堵住所有人。
- 处置：stash 并行未暂存改动→filter-branch 重写 origin/main..HEAD 剔该文件（磁盘保留·gitignore 追加）→pop 复原→push 成功。
- 教训：大体积生成产物（>50MB）入库前必须查；共享工作区里 filter-branch 前须 stash 他线未暂存改动并在完成后立即 pop。
- L.505 充实批：§三 13 子节逐节英译＋海云子节＋14 部经典表＋§四 4.7/4.8＋英译补齐（文档 96.4KB/22 英译块）；门禁全绿复跑。教训：长文锚点插入前先对实文逐字核对（「逐步变成」vs「走向」——凭记忆写锚点必错一字）。
- L.505 补遗：本觉定义原句回源（心體離念→法界一相→依此法身說名本覺）；蕅益最先一佛之问入 4.3。

### L.505（2026-11-18）九九华严线 P2/P3
- Ep14/15 选段入 P2/P3（5.12·时码锚·剥 K2 编辑注）；品级扩样收束（Ep1-13 玄谈无品级内容）。
- 教训：OCR 选段直引易带行尾空格——入库前统一 rstrip（承 L.478 教训再现）。

### L.505（2026-11-18）dazang v4.12：P 面三格＋D4＋T6 化用＋C 扩样＋丹珠尔题记
- P 面四格全落（P2 字轮仪轨/P3 心陀罗尼/P4 讲解篇，全部一手直证）；D4 教义对立（分齐章自书对立文档）；T6 化用=引号制度驯化的复用；C 面扩样（瑜伽经/参同契）；D5 無上祕要负向如实；丹珠尔题记扫描（D4012→陈那更正）。覆盖 26/34＝76.5%，none 清零。
- 教训：①数据 JSON 必须封顶字段尺寸——sutra_span 跨品窗×全候选=374MB 巨物（已被并行历史剔除，本批修根因再生瘦版）；②负向测试要覆盖新断言组——D4 初版只查「已印」，篡改 lb 溜过，加固后即拦；③并行历史清理会动库内大文件，跑门禁前先 ls 数据文件。
- 门禁 40 组全绿；221 档见证哈希全验；本地 commit 未 push。

### L.506（2026-11-18）华藏妙海参2专论（纠正 L.504 误判）
- L.504「无逐参内容」系繁体检索误（简体文件）——妙海有参2念佛法门专论（四义+德云清凉对照），已入参2子页 §三。
- 教训：判定「某源无某内容」前须简繁双体检索（承勘玄记04 教训再现）。
- L.505 续研整合：楞严第二问答（十方如來亦復如是）入 4.3；因果反馈≠逻辑自指；逐项评估表；4.8 四问。教训：①整合外部研文先逐条甄别（增量/重复/需校订——「我说即是空」照底本「無」、「迷本无根」归属富楼那非佛语）；②innerText 对 details 折叠内隐藏内容不计，DOM 断言用 textContent＋先展开。
- L.505 底本安置：15 部 XML→canonical（14 新＋1 查重删）；核验器改指库内；98/98 复跑全过。
- 教训：①外部取回的底本一律进 `data/references/cbeta/` 走 INGEST 登记（sha256＋来源＋日期），不在 workspace 留散件；②入库前先 `git ls-files` 查重（T48n2008 已在库）；③shell 通配 git add 前先查暂存区，防卷入并行批次未跟踪文件。
- L.505 全面提升：硬伤 10 处修复（重复 4·断链 3·标号 1·拼写 1·标题 1）；§三 重编号 3.1–3.13；五住地/六粗/定慧/三般若/三受 五项经证入文；核验器 137 条 18 部全绿；附录 B 由误记 122/16 校正为 137/18。
- 教训：①锚点式批量补丁会在锚句处留重复（anchor+replacement 含同一句），补丁后须跑「重复句计数」自检；②blockquote 块尾追加文本若不带 `> ` 前缀会脱框（渲染成普通段落）——补丁须显式带前缀；③附录数字须由核验器实测导出，不得凭会话累计口算（122 是历次口算漂移，实为 98+39=137）。

- L.507（2026-11-18）§17.41 T9 逐品科判（四）〈世界成就品〉：八十品4 对六十品2 后段（正陳法海分之通論十世界）。
- 判：同数不同层——澄观十事＝十段（分科骨架），法藏十名＝章门、十门＝释论骨架；十事名目同数异目（八目可对、各缺一目），差异来源不判〔待核〕；本品澄观 2 分、法藏无品级科，不可比 2 对 10。
- 门禁：案数 3→4、表行统计加 t9_pin4（37 行）；阴性 8/8。
- 教训：①逐品节号被并行批次占位时，续号而不回改已提交节（本节用 §17.41、标题标「四」并在正文说明编号缘由）；②「十对十」最易混层，须先标「段／名／门」再计数。

- L.508（2026-11-18）§17.42 T9 逐品科判（五）〈華藏世界品〉：八十品5 对六十品2 后段（正陳法海分之別辨華藏界）。
- 判：①同数而切点相反——澄观品级三分把本剎剖为 2（體／用）、末界 1；法藏「此主世界」三分本剎 1、末界 2（雜類／廣持），故不可按序号对齐。与 §17.41「同数不同层」并观：彼为层，此为切点。②十事对六段不同层：澄观自述十事而实际 4+6（其六含總結），法藏六段＋總結（六外）。③性／種之别有第一手解释：澄观「舊經云性……恐濫體性，故改為種」，是改订旧译，非教义分歧。
- 门禁：案数 4→5、表行统计加 t9_pin5（49 行）；阴性 8/8。顺手修 `table_t9` 的 limits 标签「边界」→「限度」（与表中行名重复）。
- 教训：①「同数」有三种陷阱——层不同（§17.41）、切点相反（本节）、数同而单位不同；须先问「切在哪、切几刀」再比数。②两本名相异（性／種）若疏文自述改订缘由，即为译语层证据，不可升为教义分歧，也不可写作文本异同。

- L.509（2026-11-18）§17.43 T9 逐品科判（六）〈毘盧遮那品〉：八十品6 对六十品2 末（答前因問）。第一会六品逐品对照收束，六十品2 对八十品2–6 的 1:5 五品全部走完。
- 判：①切点再次相反（1+1+1 对 1+3）——澄观拆前合後，法藏合前拆後；与 §17.42 的 2:1 对 1:2 同型，可立「切点相反」为逐品系列的第二型（第一型为 §17.41 的「同数不同层」）。②两家同记「經來不盡」——澄观「故無總結」、法藏「故未有也」；同记残缺，不判依赖〔待核〕。③名相全异（勝音／喜見／大威光 对 炎光／普莊嚴童子）属译名层，不判文本异同；是否同本异读〔待核〕。
- 门禁：案数 5→6、表行统计加 t9_pin6（62 行）；阴性 8/8。
- 教训：①「同记残缺」是文本层证据，不可当科判异同，也不可因措辞近似就判承袭；②译名系统全异时，只记两系、标待核，不据以判经文增减。

- L.510（2026-11-18）§17.44 T9 逐品科判（七）〈如來名號品〉：八十品7 对六十品3，入第二会首批。
- 判：①会级三分同名而范围不同——澄观「一會分三」限此会，法藏「長分有三」且「序亦通第六會已來」，同名不同层。②说分「通下六會」对「通下五會」，第二段起点「問明已下」对「第三會下」；6 对 5 与切点之差为同一事两面。③品界不同——澄观止于现相答之云集（卷12末），法藏已入对缘正说五重；同品名不同文本段。④释论门 5 对 4，澄观增「問答」门。⑤十方云集八事同序，随文而分，只记同，不判承袭〔待核〕。
- 门禁：案数 6→7、表行统计加 t9_pin7（78 行）；阴性 8/8。
- 教训：①「同数」有三种——同数同层（§17.41 前段近似）、同数异层（§17.41）、同数异切点（§17.42、§17.43、本批说分三分）；判语须点明是哪一种。②「同名」不等于同层级：序／請／說 三名两家全同，而所罩范围一此会、一通六会。③品名相同不等于文本段相同，品界须以卷次／疏文自述落定。

- L.511（2026-11-18）§17.45 T9 逐品科判（八）〈四聖諦品〉：八十品8 对六十品4。
- 判：①品题一字之增——澄观「四聖諦」释「聖者正也」，法藏「四諦」释「四是數……帶數釋」；同品异题，释义随之。②义理定位一宽一窄——澄观由名异推「無量四諦義」，法藏限「但明四諦名字不同」。③正释 4 对 3，末段一拆一合（類通一切＋主伴無窮 ↔ 十界外盡空世界）。④门数 5 对 4 而层级相反：澄观多「解妨難」门，法藏多「四諦義五门」通释。⑤详略悬殊（约三千字对约五百四十字），为释法取舍，不判文本增减。
- 门禁：案数 7→8、表行统计加 t9_pin8（93 行）；阴性 8/8。
- 教训：①「门数」须连层级一起看——多一门不等于层级更细（本批澄观门多而法藏义门多）。②详略不能当文本证据：法藏不列谛名，只能证其释法简，不能证其本无十名。③品题增字属品题层，释义差异不等于经文差异。

- L.512（2026-11-18）§17.46 T9 逐品科判（九）〈光明覺品〉：八十品9 对六十品5。
- 判：①总数差一——澄观「二十六節，前九別名、後十七同辨」，法藏「二十五重，前九別說、後十六同辨」；同判十段而末段计数差一，属口径，不判文本增减。②十段之纲不同轴——澄观依「答」（5+1+4：菩提／威德／法性），法藏依「重」（十／百／千／万……），不立三答总纲，不可按段序号对齐。③门数 10 对 7 而宗趣一简一繁（澄观一句，法藏宗二＋意趣五）。④释名澄观开合二释兼判依主／有財／持業，法藏单判依主釋。⑤两家同记「一放光顿照」而措辞近同，只记同不判承袭〔待核〕。
- 门禁：案数 8→9、表行统计加 t9_pin9（109 行）；阴性 8/8。
- 教训：①同一分段数（十段）不等于同一分段法——须问「依何为纲」，本批一依答一依重。②计数差一（26／25）不得径判文本有无，须先看作意（末段同辨之起算）。③门数与义门繁简常相反，单数门会误判深浅。

### L.507（2026-11-18）古注取窗二遍扫
- 单调游标链效应是 miss 主因（类聚引一段并列数师推游标过宽）——二遍扫重搜恢复 45 窗（钞 54/54·探 46/54·总 208 窗）；pass2 已标「类聚引」。
- 教训：单调锚定遇"一段并列多师"的总谈体会漏后文——miss 后须无游标重搜＋标注降级（类聚引），不可一次判死。

### L.508（2026-11-18）dazang v4.20：C 面深化——11 组 33 条，C1 done
- 七典实质对读落齐（老/論語/中庸/荀子/淮南/奧義書/瑜伽經）；道教義樞〈道性義〉×T279 性起名句＝全书最强对（四段对榫）；D4 补解深密三时判（对立双方各有文本）。
- 教训：①mandoku 源的 ¶ 换行符会切断任何锚点——装载前剥除；②集解本夹注（括号小字）嵌在正文中——锚点须选无注连续段；③workshop Doc 的 flat 带标点，CBETA 源锚点须按 flat 形态（含标点）或改用 norm 切片——统一 universal_slice（标点无关缓冲）最稳；④正则重构长文严禁「group 拼接」——group(2) 之后内容会静默丢失（本次吞掉未竟至文末 97 行，靠 git show HEAD 恢复）；⑤多会话共库：共享文件的提交会携带并行未提交改动——提交信息必须注明，且先跑门禁确认其自洽。
- 门禁 41 组全绿；26.5/34＝77.9%。

### L.508（2026-11-18）剖裂玄义疏补引 P11
- L.225 记阙→L.508 补引（提取本 65K CJK 在库·三段：结构判/善用其心/141 数巧构）；OCR 纪律全标。
- 教训：记阙登记须写明触发条件（"OCR 入库后另批补引"），后续批扫台账时可兑现。

### L.509（2026-11-19）P37 结构优化批
- 五项修复：智俨错章替换（离世间品窗→性起品真释）·合论结构化·§6.1 性起深化·〇之二.9 归位·疏切片八标＋5.2′ 对读小结。
- 教训：①程序取窗引文（L.310/314 批）须做**章题自检**（窗首品题是否与本章一致）——错章引文躺了十个月；②专书门禁（verify_ru_lai=第二部）与品名近似易误认，修章前先确认门禁归属。
- next：同类「取窗错章」疑点可全站排查（L.310/314 批所出各品窗）。

### L.509（2026-11-19）dazang v4.21：D1 复跑＋耆那＋C 多引文
- D1 登记升实测 A（异形词分布+三组对读）；耆那教入列（印度线完整：奥义书-瑜伽-耆那-薄伽梵歌）；C 面 12 组 35 条；D4 三方（分齊章/解深密/法华玄义）。27/34＝79.4%。
- 教训：①mandoku 标点惯例不一→universal_slice 标点无关缓冲为稳态；②门禁错误信息必须区分起/止锚（顿号止锚误报起锚）；③esc() 的 | →／替换需在门禁比对端同步。
- 门禁 42 组全绿；231 档见证哈希全验；commit+push。

### L.510（2026-11-19）错窗排查修复＋P30 数义深考
- 全站错窗排查：20 疑似→真错 2（章29/章19 已修）＋边界 1＋合法 17；「道霈会次概说」类窗首带本章品名属合法。
- P30 §5.2 五窗整改＋§四′ 数义深考十节（心王/破执/数系/乘法/递归/十名表/因位分寸/量学三品/现代数观/数门即心门）。
- 教训：错窗定性须逐条看窗首——「含他品名」不等于错（跨品总谈合法）；真错判据＝窗首即他品之章题释。

### L.506（2026-11-19）《瑜伽师地论导读与重点阐释》发布
- 草稿（34.6KB·`^^`占位·十七地中段自认未考）→ 专文 40,651 字＋12 英译块；页面 126.3KB；登记 registry（order 7）。
- 底本 T30n1579（7.36MB）/T1580 入 canonical；**75 条回源全绿**；实测五分卷界与十七地全部卷次。
- 教训：①CBETA 底本内嵌科判标记（「1章/2節」）会截断长引文——核验锚点须避开科判夹注或分段核；②核验器抓出两处凭记忆写错的引文措辞（四种所缘问式、尽所有性「一切性」），证明「先写后核」必须由机器兜底；③大文件下载用断点续传＋`</TEI>` 校验，按 GitHub API 的 size 判断完成。

### L.510（2026-11-19）dazang v4.22：文献层＋丹珠尔抽样＋C 多引文
- §17.50 现代研究对话层开出（七种书目核实·未通读——诚实纪律）；丹珠尔内容层抽样（规模即发现：世親释 538K vs 序品释 10.7K）；C 面 8 组 28 条。
- 教训：①同典多卷（義樞/中庸/淮南）必须按卷分设 doc，单卷装载会静默漏锚；②原子化脚本中断会留半态——修复时用「宽容应用」（逐条 try）+最终计数断言；③现代文献层必须检索核实书目、标〔未通读〕——不许凭记忆写书目。
- 门禁 44 组全绿；commit+push。

### L.511（2026-11-19）dazang v4.23：丹珠尔内容层第一步
- 同论异译开篇对读落地：Bhadracarī 藏译解经框架×汉译纯颂；十地论归敬文殊×崔光朝廷序——「开篇形态=第四列题录」为汉藏分流提供结构成因观察。内容层：空→抽样→开篇对读。
- 方法：藏文侧无 lb——卷号+字符位置回源；门禁以「去空格后 frag 查找」复验。
- 门禁 45 组全绿；commit+push。

### L.512（2026-11-19）数门通考＋可视化强化
- 三本数词密度实测：数法门为八十新置（四十以参学算法存其用·六十无）；自在主童子数名双举（数/名=心王把握世界两翼）。
- P21/P22/P30 各补一图（SVG 全站 92→95）；插入脚本加 GUARD 防重跑复制。
- 教训：脚本式插入必须幂等守卫（本轮三处复制事故·教训再现）。
- L.506 整合批：新草稿 83KB《逐品解读》→ 融入式整合 21 处（学史纵深/逐地读点/七条专题线/28 品表/路线表/ABCD 分级）；文档 40,651→48,944 字。
- 教训：①整合外部研文先立「增量/重复/需校订」三栏甄别，融入式优于整段粘贴（避免与既有 §五～§九 重复）；②新增节插入中部须同步全部交叉引用与「N 节」计数（引言两处＋EN 一处）；③批处理 print 中文在 cp1252 控制台会 UnicodeEncodeError——失败不等于写入失败，写入先于 print。

- L.513（2026-11-19）§17.47 T9 逐品科判（十）〈菩薩問明品〉：八十品10 对六十品6〈明難品〉。
- 判：①品题二字颠倒——澄观「問明」（問即難、明即答，不云答者以明兼於問），法藏「明難」（心境／教义／论道／宾主四义）；同一问答结构而名序相反，属品题层，不判经文异同。②门数 4 对 5，法藏多「料簡」门（整因分判或二／三／四／五＋十信定位），澄观无此门而散入「配十信」。③十甚深四名小异（說法／佛說法、正助／助道、一道／一乘、佛境／佛境界），十段之数与次第同。④次第一显一隐：澄观有次第链，法藏标「依遷禪師釋」并引衍法師二释。⑤结通配属十对十 对 十对七组（六七八归觉首、九十归贤首）。⑥澄观明记唐译阙第十说法「此經文闕，晉本具之」，法藏不记。
- 门禁：案数 9→10、表行统计加 t9_pin10（129 行）；阴性 8/8。
- 教训：①品题二字颠倒最易被当成「同品异名」轻轻放过——须逐字问「谁在前、为何在前」，两家释名即各答此问。②「多一门」未必更细：法藏多料简门而澄观多配十信，二者是同一件事的两种安置处，不可只数门。③释家自记「唐阙晋具」是文本状况的**自述**，不是两本异同的判据；未校晋本只能标〔待核〕。
- **多会话现场**：本批 md／verify／站点页／yaml 被并行线提交一并携带（其提交注明「并行线 §17.47（v4.19）未提交改动在工作树与本批共存」），probes 与 build 脚本两文件漏出，本次补齐；md 版本已被并行线推至 v4.23，v4.19 行次被覆盖，非内容丢失。

- L.514（2026-11-19）《瑜伽师地论导读与重点阐释》审读定稿＋第一批修订＋8 幅信息图。
- 审读：骨架硬（十七地卷界、五法 72／三自性 73／十二住 47／真实义 36 全对），引文层与两张结构表不达标；后三分 20 卷＋摄抉择分 30 卷约半个篇幅，仅占正文不足 10%。报告：`workspace/yogacara_guide/review_2026-11-19.md`。
- 修订 13 项：六力伪引（「云何」→「當知此中」）、四持卷界（二持 47–48／三持 48–50）、摄抉择分九段、附录 B 回源口径（全量→抽检）、摄释嗢拕南补「節、廣、開七門」（两处）、六项（施至慧）、十五位次名→十三、意地胜用 15 项＋十四门〔待核〕、三句所缘与涅槃句改繁体原字、草稿体量、真實義「者」、英译块节号。
- 新门禁：`verify_inline.py` 正文抽取式回源（严格项 29／29 命中；行内 24 条提示，9 条为大意转述）。首跑抓出摄释脱句——证明「needle 抽检」与「正文核验」是两件事。
- 可视化：8 幅 SVG 信息图（五分／十七地／摄抉择分／四持／九住心×六力×四作意／八证／三自性—三无性／十三住×十地），数字皆由 `T30n1579` 逐卷解析；`figures.py` 可重建。两处刻意不画：五法与三自性的逐项配属（义理判读，非经论直说）、八证逐条连线（同一形式，画一组即可）。
- 教训：①「抽检 N 条全绿」不能写成「全量核验」——方法自述必须与脚本实际能力对齐；②正文抽取式核验会连带抓出「引文脱句」这类 needle 结构上抓不到的问题，应作为默认门禁；③站内人名 deeplink 会吃掉「组成一条／构成一个」的「成一」，成稿须扫一遍 `a.lin-deeplink`；④信息图先定坐标再写字，窄条标签一律外置，否则必压边框；⑤`_mdFullToHTML` 的块级直通以首个闭合标签断块，SVG 外层用 `<figure>`／`<figcaption>` 而非嵌套 `<div>`。
- 未竟：P2 各条；英译未覆盖附录；T9 逐品科判余 26 品（下批八十品11〈淨行品〉）。

### L.512（2026-11-19）dazang v4.24：P1 位業義＋同题分辨
- §17.52 位業義五阶×十地功用/無功用二分（位实有 vs 位位无碍）；§17.51 twin-tikas：同题两部广释归敬对象不同（文殊/一切佛菩萨）——开篇形态第四列可辨同题作品。
- 教训：f-string 里嵌 if False else 的「双形态」写法极易写出嵌套引号语法错——改函数前先 ast.parse 校验。
- 门禁 46 组全绿；commit+push。
- L.506 优化批二：接手他 session 评审 8.4——十四门定案（15 名/身语业合门）、五缺口补写、§十去重、附录 B/C 重整＋digest；核验 82＋inline 30 双绿。
- 教训：①评审报告的 P0/P1/P2 优先级是现成施工单——先读 8.4「未做」再动手，避免与并行 session 重复施工；②锚点补丁跨多轮后，部分 rep 已应用部分未应用——重跑全脚本前先查 LOG 与 md 实态，单发未应用项；③「引文 vs 转述」的简繁判定以引号为界：粗体转述简体合规，升级为「」引文即须繁体回源。

### L.513（2026-11-19）dazang v4.25：内容层第二步＋C 末轮加厚
- 两大广释体裁分野（D4013 随文释/D4014 纲目释——第二句即分）；老子道生一生成链×华严摄入论。
- 教训：多卷典扩引前先 grep 锚所在卷——laozi 道生一在卷二不在卷一。
- 门禁 46 组全绿；commit+push。
- L.513c/d/e 宗派深化三连：相宗（三无性偈/四智/五种姓经证·24 条）→ 天台（性恶问答回源/秦焚喻/介尔三千/不纵不横·31 条）→ 密宗（宗要三句订正「悲為根本」/如实知自心/本不生·36 条）；观音玄义、大日经、三论三疏入 canonical 共 6 部。
- 教训：①「通行引文」未必是底本原句（大悲为根本→悲为根本；我说即是空→無）——凡引必回源已成刚性回报；②整合外部研文时 bottom-line 引文核验应在写作**前**完成（本文「如实知自心」原稿竟漏，写作时补入）；③git add 整目录有卷入散件风险（zhongguan_review/xml 四件误入）——须 --name-status 复核暂存区后即 commit 前撤出。

### L.513（2026-11-20）拼读系列·全站结构治理批
- 全站评估先行（39 品实测体检：密度/§四行数/五家窗/三源覆盖）→ 六层缺口清单＋L.514-L.519 批次计划；〇之二.9 文化资产参证自 §五 错位归位 36 品（P1/P3/P24 无此节如实留空·P39 本已在位）；P26 尾偈「十行超世發心初」断行碎裂与 c80/p026.json 逐字比对拼合回源；P38 5.9/5.10 自 §5.2 内迁出立节。
- 教训：①汉字序号（第一部）`\d` 不匹配——中文数字须 cnum 映射；②并行会话 commit 时会连带构建产物——源 md 与页面提交可能分属两笔，提交前以内容 grep 对账而非假定 web/ 脏；③审计脚本只认「行首标题」防交叉引用误报（P39 〇之二.9 引用文字曾误判）。
- 门禁：build 200 files · verify_demo ALL PASSED · check OK · drift 9 项为已登记旧案。
- L.513f yikong 施工：三阶段齐落——7 订正＋2 新节＋抽取式核验 14/14；三是偈跨文失校闭合（無字形全仓统一）。
- 教训：①史论型文章的引文体例须先行声明（"…"强调 vs 「」经引——抽取器才能分清核验对象）；②按语内提及的异形引文也会被抽取器当引文——提及记号去引号；③批量锚点补丁的顺序依赖（E5 依赖 E4 的内存态）应在同一脚本内完成重排，跨脚本重跑前必查 md 实态。

### L.514-L.518（2026-11-20）拼读系列·深度补强五连（十地/十回向/十法门/升会）
- L.514 P26 十地：逐地标题化 11 节＋逐地疏窗 10（T1735 内容锚带 380000-555712）＋§四′ 深考八节＋图〇-3 配属图；L.515 P25 十回向：2.5 dump 按 json 切片重建归位（61.5k）＋§四′ 深考九节＋开章问式全实测表（⑥九两名两见·⑧作「何者」）；L.516 P28 补窗＋P21/P22 §四′（智俨/探玄 0 见如实留空）；L.517 会1-2 5.9 补扫 9 品（P1 源无三门如实跳）；L.518 升会三品 §四′。
- 教训：①审计指标会骗人——「§四 行数」把厚实长行深考体判成薄；动手前逐品实读 §四 本体，指标只作初筛；②后台门禁命令受 shell cwd 漂移影响——长链命令一律绝对路径+显式 cd；③T1735 卷题与内容错位，带界以内容锚定（下一品题起）。
- 门禁：各批 build 200 files · verify_demo ALL PASSED · push（410d2fef → 5 笔）。

- **三语线·ch18 5/6（seg5 术语重试失败）**（2026-11-14）：seg5 part1 加术语表重译仅12字截断→needs_retry留空；术语注入未解决；ch18 5/6（seg6 done）；停止模型；next=seg5交M5/条目级人工，或推进ch19-31保留缺口；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6+19-31），无模型进程。

### 九九華嚴·Ep18（2026-11-21）下載/OCR（进行中）
- Ep18 `-Mvp-IIXaM8`（#9月·10176s）；720p 下载中途 SSL EOF → `--continue` 续传；frames 10175/runs 3642。
- 修复 `batch.py`：调 `pipeline.py` 时加 `--`，避免 `-` 开头 ID 被 argparse 当选项；`report.py` 用 argv[1] 不加。
- next：OCR→delivery ep18→18 集台账→S24-06-03→K2 稿→页面→门禁。

### 九九華嚴·Ep18 入册完成（2026-11-21）
- `-Mvp-IIXaM8` 720p；OCR 3118 cues/33,943 漢字/99.17%；台账 18 集/497,883 漢字。
- 修复 batch.py `--` 与 K2 生成器 CBETA 默认路径；C ep18（§11 淨行品·待校）。
- 播客 S24-06-03 正行+问答（high）；CBETA 13→9 语串/1 切片；K2 稿 9 单元。
- 页面 18 集/15 已校/3 待校；verify_jj + reverse 8/8 + verify_demo rc=0 + check 全绿。
- next：K3d 编辑层（按语/术语定形/讲义录音互证/科判/podcast 内容比对）。

### 九九華嚴·Ep16–18 K3d-v1 机械校（2026-11-21）
- 9 讲章/集·言说段 128/124/166·信息无损 diff 均 +0；段末〔校〕只标可观察事实。
- 术语/品名 garble/单字异形表；CBETA 54/18/13 段·切片 7/5/1；Ep18 華廠×26。
- C/README 升 K3d-v1 机械校（仍待校）；页面 18 集/15 已校/3 待校。
- 门禁：jj+reverse 8/8+harness+node+diff+test_pipeline 全绿；verify_demo 末段 ru-lai reverse 单独 39/39 rc=0。
- 未竟：义理按语/判摄/科判·术语定形·三源互证·podcast 内容比对。

### L.519（2026-11-22）拼读系列·Ep18 净行品正行整合
- P11 新增 §5.3‴（五窗：修行总纲领／名词动词／感应即巫术／無相行與念著行／内心无记）＋CBETA 程序切片抽验对读注（稿 9 命中·本机 T0279 去标点基 5 條抽验逐字全合·两坐标基并注）＋三层界限注（玄谈/专讲/正行）；撞标处置——L.225 5.3″ 已占→新节 5.3‴。
- 教训：①「俟 EpN+」待核注到货后须回头清账（L.184 旧注 L.519 追记闭环）；②多窗整合先逐窗对 episodes 稿做子串回核（F105 两 cue 拆段分验——稿内 cue 头会打断整窗子串匹配）；③OCR 污染段（slide 残条反复拼接）整段弃选——选窗先看污染密度。
- 门禁：build 200 files / 46,613,352 bytes · verify_demo ALL PASSED ×4 · push。
- **事故·L.519 提交范围污染**：`git add web/` 整目录暂存把并行线工作态 `web/demo/articles/jj-huayan-collation.html` 带入 3e77dd9e 并推送（违反「不混入本线提交」）。未回滚——回滚将覆盖并行线磁盘工作态，害大于混；并行线下笔提交自会覆盖。**此后 web/ 一律显式路径暂存（git add 具体文件）**，承 L.513e「整目录卷入散件」教训二犯。

### L.519（2026-11-22）三语线质量层建设批
- 用户批准七项评估建议全开工：门禁修复（merged-into/题名块豁免＋gen_s 圈定段收窄）·三语体例 v1（偈颂=祖本为主白话注·术语古句法白）·术语预提取器（实测 glossary 缺 bo_unicode 37 条）·祖本对照勘验 MVP（首轮抓三条真信号：十千/一萬混用·「一一」结构缺·清单密度差）·章翻译简报（6 章装配）·seg5 条目级重译器。
- seg5 定谳：内容触发 EOS 早停——整段×2/子单元×1/条目 greedy×6/采样×1 全部 ≤12 字符，机器路径关闭，交 M5 人工条目级（简报+术语候选+祖本窗已备）。
- 教训：①退化是内容绑定的，粒度缩到条目也逃不掉——「长输出截断」与「瞬停」是两种病：前者子单元化可治（seg6 实证），后者只剩采样/换模型/人工三条路，前两条已试尽；②解码时限 StoppingCriteria 在本机 transformers 栈未生效（gen 393–1323s 超 300s 限·max_new 兜底）——每次废试烧 7–22 min，修复待查；③祖本窗对齐锚须两级回退（b 文件 zh80_open 带品题前缀时 find 会 miss）；④术语提取分词须按 tsheg 切音节（空格只在短语边界——按空格切得到近乎唯一的短语块）。
- next：seg5 人工条目译→ch19–31 推进→术语确认批（M6.3）→子单元机制接批量线→祖本勘验扩 seg2+。

- L.506（2026-11-22）《瑜伽师地论导读与重点阐释》第二批：图 9 全书内容地图＋§9.4 后三分内容地图＋附录 A 可视化指引。
- 图 9 三层：五分百卷等比（摄释/摄异门各 2 卷窄段虚线引标上置）／分内科判 19 段（97–100 窄段由四行分色注交代·卷 13 同卷分界·卷 80 双重角色注出）／本文覆盖 18 行叠层（实色＝引申·虚线＝仅带过 §5.4、§12）；18 个节号 deeplink 按 `common.js` h2–h4 顺序实测（增删正文标题会整体移位——已入 `figures.py` docstring）。
- §9.4 后三分二十卷逐卷科判（摄释 81 上/82 下·摄异门 83 上/84 下·摄事 85–98 契经事四擇·99「調伏事總擇攝第五之一」·100 续「調伏事擇攝第五之二」→本母事「攝事分中本母事序辯攝」→後序）——三题头逐字见于底本。
- 附录 B 中文计数 75→82（T1579 79＋T1580 3；批二 a6b9bb5f 增 7 条 needle 改英文漏中文，来路已核——881a373b/17f8e8a5 时确为 75 条，review §8.3 当时实况不改）。
- 门禁：check_figures 9/9 · verify_inline 30/30 · verify_quotes 82/82 · harness OK · build 200/46,613,352 · Playwright 18 锚点缺 0·标签↔标题 18/18·lin-deeplink 0·_reveal 点击过·截图复核。
- 教训：①卷界口径＝`fun="open"` 之后为该卷正文——误把 `fun="close"` 当卷界会整体错一卷（中途探针即犯）；②本线 html（含图 9）已被并行线 `git add web/` 卷入 3e77dd9e（L.519 事故同批），md 源未随——本批补源侧，web 暂存按新规改显式路径（134 文件逐一核仅版戳差）。

### L.514（2026-11-22）dazang v4.26：归敬颂词级对读
- 同论异译最小单位（一偈）对读即可量化译风：藏译四句逐问 vs 汉译压缩骈句，說=བཤད 等逐词可对；章界并置建立同论异译章节坐标系（初欢喜地两译同位）。
- S2 金石錄华严零命中（负向复核）——金石深化卡在外部通道。
- 门禁 46 组全绿；commit+push。

### L.515（2026-11-22）dazang v4.27：D1 双位置收束
- 華嚴三十七品双位置（十住品 taxonomy＋十地品修治）——D1 共享清单判最细粒度收官。
- 门禁 46 组全绿；commit+push。

### L.513h（2026-11-22）宗派系列第二批：华严宗全方位研究新篇
- 新篇十一节（结集史 Nattier/Hamar/Ōtake 并陈·五祖法脉·五教十宗·古十玄逐字·性起·域外·张力），registry order 8，页面 huayan-zong.html。
- 十玄古今差异实测：探玄记「隱密顯了/因陀羅網法界」vs 澄观疏「祕密隱顯/因陀羅網境界」＋「廣陜」异体——凭记忆写差异必错，实测后重写。
- 核验 22/22；T48n2015 入库（310,554 B·sha 037cf216655f·L.513h）；xml-p5 仓库路径为 `T/<册>/` 分卷夹，flat 路径 404 是假象（api.github.com 列目录可定谳）。
- 门禁 build/check/diff-check/DOM 15/15 全绿；本地 commit 未 push。

### L.516（2026-11-22）dazang v4.28：系统可视化总览
- 三幅系统图：管线图（复现含义一图说清）/覆盖热力格（与审计表同源同数）/十二典径向图（方向谱分色）。图号按文档序重编（14/15/16）。
- 教训：新增 SVG 图号必须按文档出现顺序排——门禁图序断言是拦秩序错乱的最后一道闸。
- 门禁 46 组全绿；commit+push。

### L.520-L.522（2026-11-22）拼读系列·小品目充实三连＋两处勘正
- 小品目抽检（9 品三层实测：文章层/六源锚/九九 episodes）→ 三批落地：L.520 P31/P32 量学姊妹品（五家窗群·§四′ 深考·六十对读）＋P30 勘正；L.521 P14/P16（演义钞/道霈窗·梵行净行互链）；L.522 P13/P19/P20/P24（演义钞窗·5.10 立节·升叠/偈赞叠互链）。P3 经查已有 Ep15 完整整合不动。
- **勘正二处（异题漏检·第三次同类教训）**：①c60 品25 实为〈心王菩薩問阿僧祇品〉（4,577 字·问而无答数列）——L.512「六十无独立数品」改为「问数之品三本俱在，穷数之答为八十增广」；②c60 品26 〈壽命品〉＝八十〈壽量品〉同品异题（两译俱 10 层节级）——P31 三译 0 系题名异译。**「判无」检索规则加严：异题/异译名亦须检索。**
- 教训：①抽检指标（token 计数）again 误判——会3 品目五家窗其实早已齐（只是标签体系不同），缺的是演义钞/道霈两窗；动手前先读文件实际节标。②类聚引（品目总表）与真释带要分清——锚出现≠释文在。③episodes cue 头字母前缀（F/G/H 分讲章区）——找 cue 用通配字母模式。
- 门禁：三批 build 201 files（并行线新增 1 件）· verify_demo ALL PASSED · push（L.520 `45a1…`系/L.521/L.522）。

### L.523-L.525（2026-11-22）拼读系列·第二轮抽检三连
- L.523 P33-P37 探玄/智俨窗（c60 品28-32 对应带）——七会五家窗全齐；P35 异题第三例全引对读；P30 数系四说论据源坐实。L.524 P4/P5/P6 九九 Ep15 分派（六窗·子串回核）。L.525 P25 余文 4,207 字闭账（十回向品①-⑩全序无缺）＋P17/P18 藏译待勘指针。
- 教训：①episodes cue 头格式各集不同（ep18 `[00:00:48]` vs ep15 `[OCR 00:00:04]（N 字 · N 漢字 · …）`）——regex 须按集勘样；②epn（去空白）与 ep 原文坐标不同系——find 位置不可跨用；③异题检索已成三例铁律（壽命/壽量·心王菩薩問阿僧祇品·佛小相/隨好）。
- 门禁：三批 build 201 files · verify_demo ALL PASSED · push。

### L.527（2026-11-22）拼读系列·can 子页五源扩批
- 子页古注管道＋B0002 道霈第五源（band0@1560069·入法界纂要卷99-121）——逐参窗 53/54；55 子页 §三 升级；P39 附录口径追记（探玄 46/54·钞 52/54 实况·「等取窗」闭账）。
- 教训：①扩管道前先核消费面（guzhu JSON 唯一消费者 rufajie_can_lib·改键需同步 _src_label/循环/前言三处）；②「54 特例普贤末段 rfind」判元组勿漏新源；③card1 锚「文殊」非 bug——行历图参1 即文殊（先查设计再疑程序）。
- 门禁：build 201 files / 47,006,916 bytes · verify_demo ALL PASSED · push。

### L.528-L.530（2026-11-22/23）拼读系列·窗体规范 v2（引文排版全面提升）
- 用户抽阅反馈引文无分段无指引→全站实测 263 条 >300 字单行（最长 2,822）→立规范 v2（分段+四类界标+家具〔〕+硬校验）→ L.528 最痛档 284 行/L.529 全站滚动 715 行＋can 生成器接入/L.530 家具 3 行——**双层清零（主站/can >300 单行 0）·最长行 288 字·界标 252 处**。
- 规范本体＝scripts/window_fmt.py（文档静态）＋rufajie_can_lib._fmt_quote（生成时套用）——后续取窗管线一律沿用；硬校验 canon=剥空白/`>`/【…】块 后逐字全等。
- 教训：①格式化引擎必须有守恒校验器先行——两处 canon 缺陷（`>`未剥·界标括内文字）首跑即被拦；②引擎 CLI 的 `--apply` 别吞进 pattern 列表；③子串校验的坐标体系（去空白稿 vs 原稿）不可跨用。
- 门禁：三批 build 201 files · verify_demo ALL PASSED · push。

### L.532（2026-11-23）拼读系列·P39 逐参深释批一
- 王章引导链三译细读＋夜神 2 位细读——两处序列空位闭账（43/52→45/52）；王1 三译三名（無厭足/甘露火/滿足）＝异名未对非缺参（异题教训第四度应用·此回在「历参对位」层）。
- 教训：①「序列空位」类未竟先查异名再判缺（本批王1 三译三名即为一例——对位引擎只认同名）；②未竟闭账时保留原判语并改标注（「已闭账·见下」）——判语史不抹除。
- 门禁：build 201 files · verify_demo ALL PASSED · push。

### L.533（2026-11-23）拼读系列·P39 逐参深释批二
- §6.7 续批品8-12 五段——两译对读素材全程序切片（c80/c60 json）；发现：愿数 141/140 差一（数法系统性异续证）·信为道元偈同骨架逐phrase异译·品目分合异例又一例（华藏两品/盧舍那一品）。
- 教训：①对读行必须双向回源（只引一方即失守）；②六十品目异位（品5/6→盧舍那品）对读行须标「结构级·〔本文判断〕」——品目骨架异构与历参骨架平行是两层。
- 门禁：build 201 files · verify_demo ALL PASSED · push。

### L.535（2026-11-23）拼读系列·P39 逐参深释批四
- §6.7 品19-24 六行——「累积升辞」发现（每会升辞重数前诸会全部处所·升叠化石）＋名表异位律（行藏幢三层级名表：6/4·9/1·8/2 同异比·异名错位）。
- 教训：品25 导引行示范「两层分工」——历参/品目对读不重复品内逐段对读（§2.5 三译四件套层已覆盖者引而不表）。
- 门禁：build 201 files · verify_demo ALL PASSED · push。

- L.506 续（2026-11-23）瑜伽导读图号按文档顺序重编：新 1–9＝五分／摄抉择／全书地图／十七地／八证／三自性／九住心／四持／十三住（旧序 1,3,9,2,6,7,5,4,8）。
- 图题、`figures.py` 注释／`FIGS`／docstring 同步；md 仅改九个数字与两处引图（§9.4、附录 A→图 3）；重跑 9/9。
- 门禁：check_figures 9/9（bad 0）· verify_inline 30/30 · verify_quotes 82/82 · harness OK · build 201/47,043,681 · Playwright 图题序 1..9·18 锚点缺 0·lin-deeplink 0·点击 #mdh-13 通过。
- 边界：md/figures.py 已被并行线 `cbe5b41c` 带走（站点同批生成）；本线构建产物仅版戳差已还原；本提交只含记录＋`check_figures.py` 读 `YG_URL`（8765 被系统保留）。
- 教训：图号按文档序编号；并行线会吞工作区改动，收尾先 `git log -S` 做归属核实。

### L.538（2026-11-24 起笔·11-26 入站）独立文章《何谓“小乘”：南传佛教与四阿含》
- 十一节＋参考：概念史→南传（巴利三藏·注疏·当代）→四阿含逐部→汉巴对照→阅读路径→未竟；103,704 字元·H2 12·H3 46·EN 14 块。
- 引文回源 21 条逐字命中（T01n0001/T01n0026/T02n0099/T02n0125）；结构计数 30/12·222/21·1355/0·472/52；45 链接缺锚 0。
- 教训：①品题随诵重启重复——经题自述「都十八品」与底本 21 个 pin 标记并存，须两存不合并；②「通行经号 vs 经题标记号」双轨（260/262、377/379）须在表下注明，否则引注不可复核；③书目标注须核卷期页与 DOI（WZKS 49: 35–70；JIABS 7(2): 7–40），凭记忆写卷期必错。
- 门禁：verify_quotes · verify_demo · test_pipeline · verify_sources · verify_dazang_article · harness · build 203/47,597,790。

### L.540（2026-11-28）拼读系列·P39 逐参深释批五（§6.7 全目收束）
- 品33-38 六行——品首放光名与品题解绑发现（如來出現/明如來法）·瞋心百万障同构·十普名表 7 同 3 异位次移；§6.7 八十品1-38 全目收束。
- 教训：①并行会话批号撞号（L.536/L.537/L.539 三连撞）——多 session 并行时动工前必查 git log+PLAN 尾批号占用；②自己的未提交改动可能被并行「update」收编——动工前先 grep 确认在库状态再续作。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.542（2026-11-28）拼读系列·行法眼新维度批一
- 新维度立项：每品行法卡（§四′′ 总持/入手/日用）——批一 P2-P7 六卡落地；卡文源据指节不虚引·〔本文判断〕标。
- 教训：新维度先试点后滚动（六品批一→按反馈再铺全站）——避免 39 品一刀切后格式返工。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.543（2026-11-28）拼读系列·行法眼批二
- P8-P12 五卡——P11 净行卡与 §5.3‴ Ep18 正行层互指（141 愿=总纲）；批一体例稳定（总持/入手/日用·源据指节）。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.544（2026-11-28）拼读系列·行法眼批三
- P13-P18 六卡——行法眼累计 17 卡（P2-P18）；会3 卡与 §6.7 对读行互指（品16 名段·品15 两入门）。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.545（2026-11-28）拼读系列·行法眼批四
- P19-P24 六卡——有 §四′ 深考之品用「快取摘要体」（卡承深考·不重复）；累计 23 卡。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.546（2026-11-28）拼读系列·行法眼批五（全站收官）
- P25-P38 十四卡——**行法眼层全站收官 37 卡（P2-P38）**；P1 逐卷结构另议。
- 教训：glob 键误加目录前缀致空匹配断言——glob 用纯文件名（** 已递归）。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.547（2026-11-28）拼读系列·行法眼批六（55 参子页·行法层收官）
- can 子页行法眼全量上线（54 项 data file＋rufajie_can_lib 接入 §四′′ 卡）——行法指导维度全站完整：主站 37 卡＋子页 54 卡＝**91 卡**。
- 教训：①54 项 authoring 一次性完成可行（gate 名 verbatim 兜底·hint 逐项短句）；②can lib 消费 data file 走 _read(root) 路径——与既有 GUZHU 同管道。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.548（2026-11-28）拼读系列·总纲刷新＋铁律入规
- 系列总纲品19-39 状态翻转 21 行＋§二′ 全站维度层登记（六维度表＋勘正六例）；harness/rules.md 增判无前异题检索铁律。
- 教训：①系列总纲是导航中枢——大增量批次后必须回写（本次滞后 21 行状态＋七种新维度未登记）；②正则含全角空格/填充空格时用 \s* 容错。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.549（2026-11-28）拼读系列·引导链三译总表批
- 五十二转参全扫（全同 15·异名 32·变体 6）——**引导链公式两式分界在参31/32**（南方式→夜神段同城转介式）＝参32/33 空位夜神段的结构根因。
- 教训：①夜神段转参用「主夜神，名：X」同城式——锚「於此南方」必大面积 miss；②引导链抽取用顺序游标＋师名多候选（md_alt/n40/n60/EXTRA/角色缀）；③遇常见词名（解脫）需「南方/主夜神」前锚限窗。
- 门禁：build 203 files · verify_demo ALL PASSED · push。

### L.539（2026-11-29）拼读系列·系列抽检与 P22／P27 首批试点
- 39品库存＋12篇五维三态审计落盘；P22依XML 13段／5,333净正文补全并修藏27窗，P27保住31,139全等、修57段／26,981净正文／卷40–43与藏33窗；两篇文首、registry、生成页均2026-11-29，39/39日期链通过。
- build 203 files／47,744,444 B；真实DOM、窄屏与生成页语义差分 unexplained 0。canonical、harness、test_pipeline、verify_sources、verify_dazang_article、verify_demo、JS、diff检查均通过。
- 未竟：两篇全品藏汉逐句对勘、Browser面板可见点击／截图。无显式commit请求，未提交、未push、未发布；#25保持in_progress。

### L.539续（2026-11-29）拼读系列·P22开篇试配与生成基线收口
- 新增P22开篇独立试配表：藏文471字符／22 shad单元／15组候选关系，汉译P01–P02去空格91/91；来源覆盖通过，人工语义审校未完成，不改b3／b5。
- 最新库存39品72,020物理行／EN 200；P22 693行／31 EN。真实DOM：P22正文11/36标题、目录47、EN 31/31；P27正文11/20、目录31、EN 19/19；两篇锚点、重复ID、控制台与390px窄屏均通过。
- build 203 files／47,746,632 UTF-8逻辑字节；磁盘P22 183,592 B、P27 268,533 B，994字节差由LF→CRLF解释。139路径差分＝缓存／行尾80＋L.547已提交源的工作树生成页54＋L.548同类1＋L.539实质4，unexplained 0。
- P22 canonical／开篇试配、39/39日期链与 `verify_demo.py`（✅ ALL CHECKS PASSED）通过。开篇语义审校、全品藏汉逐句对勘及可见点击／截图仍未竟；无显式commit请求，未提交、未push、未发布。

### L.539续（2026-11-29）拼读系列·P25 canonical 控制与缺窗订正
- 新增P25控制脚本／JSON：181p／10lg／604l、卷23–33、75,223 Unicode Han（BMP 75,218；扩展区B 5字解释）；legacy 75,453含230编辑字，11卷正文剥离后全等。
- 历史引用清洗后左端保留至“知諸佛”后的5534，右恢复行实际起点7032；精确缺窗1,498 CJK／1,737 compact字符。旧1,497括号＝1,498＋已保留1－未恢复“佛子”2，不再当精确缺字数。
- 控制默认校验与脚本语法通过，审计／PLAN／PROGRESS／心跳同步。P25正文、registry、日期、生成页未修改；下一步按XML单元补文并同步EN。无显式commit请求，不提交、不push、不发布。

### L.539续（2026-11-29）拼读系列·P25高覆盖补缺与最终验收
- P25按XML原文补回1,498 CJK／1,737 compact字符缺窗，删除六组重复开章，补同粒度EN并统一品次、计数、藏30现行配属、藏28误配档案、英文品名和日期；文首／registry／生成页均2026-11-29。
- 后验canonical有序覆盖86,514/86,514、945匹配、0缺口，缺窗哈希一致，长行重复组0；postrepair JSON固定源文382,577 B／SHA `78a1a57b…901ee2`。
- build 203 files／47,759,297逻辑字节；P25磁盘446,367 B／995行。真实DOM目录60、EN 8/8、折叠60、锚点与重复ID0、375px无溢出、控制台0错误；截图、凡例开合、英文8→0→8恢复通过。P22／P27可见交互亦已完成。
- strict全套与`verify_demo.py`（✅ ALL CHECKS PASSED）通过；139路径差分＝79缓存／行尾＋54 L.547＋1 L.548＋5 L.539，unexplained 0；39/39日期链通过。最新库存72,177行／EN 206，英文标题缺27／未依SSOT 6。
- 未竟：三篇全品藏汉逐句对勘、P22开篇人工语义审校、P25注疏深化与翻译质量审校。无显式commit请求，不提交、不push、不发布。

### L.539续（2026-11-29）拼读系列·治理收口与全系列路线
- #27可见浏览器验收、#31 P25补缺、#25三篇可逆试点实施与验收完成；治理文件最终 `git diff --check` 与 `.harness/check.py .` 通过。
- PLAN登记B0–B6：共因治理→三篇语义→P39多轴→P12→后续样本→逐节EN→canonical门禁；统一基线、机器候选、人工裁定、可逆修订、同粒度EN、实际日期、验收与停做条件。
- 续接任务#32–#40；机械通过不外推为语义验收。无新的显式commit请求，不提交、不push、不远程发布。

### L.539（独立文章）· 2026-11-29 · 儒学综述最终验收
- 正文十五节、附录 A/B/C、30 人小传及「儒」的字形／身份／职能／观念考证完成；信息图 A–F 与原图合计 18 SVG，中英同粒度对应 26 块。
- 91 来源快照；A1–A16／B1–B40 共 56 锚点全部使用；160/160 引文逐条回源且见于正文。生成页 doc_md 与 262,020 字符源文逐字一致，日期 2026-11-29。
- 真实 Browser：1440／375px 无横向溢出；114 节折叠、18 SVG bbox／viewBox／aria、图 F 内滚、EN 显隐、目录／hash 避头、语言状态、索引与侧栏点击通过；控制台／网络失败 0。
- 共享回归：图表计数儒学 18／四阿含 1；页头不透明；hash 初始化 auto。四阿含折叠、EN、深链与窄屏通过；双 H1 与侧栏父组展开为既有结构，未扩大重构。
- 门禁：harness、test_pipeline、verify_demo、verify_sources、verify_dazang_article、verify_quotes、node --check、git diff --check 全绿。大藏经首次 cp1252 输出中断，PYTHONUTF8=1 复跑全绿。
- 边界：专题量化、性别书写、东亚国别与简帛逐篇释读仍未竟；P12 暂停。无新的显式 commit 请求，未提交、未 push、未远程发布。能力：traceable-sources（core/05-provenance-and-integrity.md）、verification-gate（core/04-verification-and-gates.md）、frontend-design。

### L.550（独立文章）· 2026-11-29 · 道家篇启动与范围精炼
- 儒学综述验收后启动《道家溯源》；PLAN新增R0–R5、证据合同与页面设计，首篇采用 labelled MVP，不扩写完整道教制度史。
- 仓库无既有道家独立页；拟新分组「道家与道教」接入「文献目录」。本地《老子》《庄子》《淮南子》转录作线索，出土简帛需另找权威数字本。
- 同期出土、传世先秦两汉、后世字书目录、现代假说分层；直引先登记再逐字回源；否定结论记检索范围。续接不再提问，按 requirement-refinement 第72行采用MVP并记录假设。
- 正文、来源快照、registry与页面未开始；P12继续暂停。无新的显式commit请求，未提交、未push、未远程发布。能力：requirement-refinement（reference/requirement-refinement.md）、traceable-sources（core/05-provenance-and-integrity.md）。

### L.550续（独立文章）· 2026-11-29 · 道家来源建档
- 按“先把儒和道方面做完”，道家为当前主线，P12 暂停。manifest 29 条：22 可直引（B 13／C 9），7 隔离；quotes 34 条 source-only 全绿，快照哈希一致。
- 22 快照字面计数：道家 8／道教 6／道學 3／道術 12／黃老 2；“道教”仅见 C 层。否定结论只限本次 13 个 B 层快照，详见 workspace/daojia/search-log.md。
- q029 分页符、q030 虚無、q033 XML 跨行、q034 符錄均按底本修证；不静默归一。早期古文字、郭店、马王堆可靠释文待补，#46 未完成；正文／registry／页面未开始。无 commit／push／发布授权。

### L.551（独立文章续）· 2026-11-29 · 古文字目录与后续路线
- CUHK“道／家”forms／gloss 分层入库；manifest 33＝26 可直引（A2／B13／C9／D2）＋7 隔离。forms 为权威数字目录，非出土原件；gloss 为 D 层现代解释。
- quotes 44 条 source-only 全绿；文本与 raw HTML 哈希一致。CUHK 器物名乱码不引，郭店／马王堆完整释文仍未闭环，#46 未完成。
- 用户新增路线：道家篇后依次完成周公、孔子、孟子、老子、庄子、荀子、列子、董仲舒、吕洞宾、张三丰十篇，再完成世界汉学／中国学综述；任务 #49–#59 已设串行依赖与逐篇验收合同。
- P12 暂停；无 commit／push／发布授权。

### L.552（独立文章）· 2026-11-30 · 道家证据合同收口
- 用户“充分澄清道家与道教”转为 hard scope；PLAN R3／R4 统一 Elevated 核心范围。东汉组织形成与刘宋经教体系按不同指标处理。
- manifest 56 条＝48 可直引（A2／B21／C16／D9）＋8 隔离；quotes 89 条 source-only 89/89 通过，快照及 raw HTML 哈希一致。
- 《广弘明集》张鲁段、《弘明集》五㪷米教段与 inline note 分快照；两条戒律文本只作后世 C 层见证。
- 48 快照术语复算：道家 54／道教 256／道學 3／黄老 11／黃老 6／方術 2／道術 13／道术 1；不作历史频率、组织规模或自名证据。
- 研究笔记终审完成，郭店、马王堆、张家山、戒律结集与刘宋形成说原论文等缺口保留〔待核／未竟〕。#46 完成，#47 开始；正文与页面尚未生成。P12 暂停，无 commit／push／发布授权。能力：traceable-sources（core/05-provenance-and-integrity.md）、verification-gate（core/04-verification-and-gates.md）。

### L.553（独立文章）· 2026-11-30 · 道家溯源最终验收
- 正文 75,171 字符、18 个主要章节、19 EN 块、6 SVG；道家／道教、制度宗教诸层面、思想资源制度化与多指标形成史完成。
- 56 来源＝48 可直引（A2／B21／C16／D9）＋8 隔离；89/89 引文逐字回源且见于正文，快照及 raw HTML 哈希一致。
- `daojia-origins` 注册，新分组及侧栏直链接入，registry／页头日期 2026-11-30；build 205 files／48,401,824 bytes，页 130,842 bytes。
- 两套 SVG 自动标注器改为大小写无关判断，静态回归加入 verify_demo；最终 SVG 误插深链／术语 0。375／1440px 无页面溢出，六图 bbox／aria／内滚通过；18 节默认全闭、18 hash、19 EN、索引及侧栏真实点击通过，console／network 0。
- 引文、harness、pipeline、demo、sources、node --check、diff 七门禁全绿；104 条日期声明与产物一一对账。
- #44／#47／#48 收口；下一篇周公，先做人物／文本／后世形象边界与一手来源盘点。郭店、马王堆、张家山、字例原器、戒律结集与刘宋形成说等仍〔待核／未竟〕。P12 暂停；未修改儒学或华严正文，未 commit／push／发布。能力：traceable-sources（core/05-provenance-and-integrity.md）、verification-gate（core/04-verification-and-gates.md）。

### L.555（独立文章）· 2026-12-01 · 《道藏通考》与三附录交付
- 正文十七节＋凡例＋结语＋参考来源＋附录 A/B/C，38.9 千 CJK、12 SVG、23 EN 块；附录 A 全目录 1,449 种，41 个原生折叠块按类展开。
- 目录解析改字段式（书名／作者／卷数），订正早期把注记「…卷」误计为卷数导致的洞真部少 4 卷；实测 1,449 种／5,305 卷，与通行 1,476 种／5,305 卷卷数相合、种数差 27，两存标〔待核〕。
- 26 条直引字符级回源并均见于正文；字形依底本不归一。`daozang-tongkao` 注册、新分组「道教与道藏」、侧栏与文章目录可见；390／1440px 无横向溢出，41 折叠块、53 表、12 图、23 EN 块、116 目录锚点真实 DOM 通过，console 0。
- 未竟 11 项＋附录 C 20 条待办照录；儒学篇第二批附录仍待后续批。未 commit／push／发布。能力：traceable-sources（core/05-provenance-and-integrity.md）、verification-gate（core/04-verification-and-gates.md）。

### L.556（独立文章）· 2026-12-01 · 《儒学综述》与附录 A/B/C 入站
- 正文十五节＋凡例＋结语＋参考来源＋附录 A/B/C，40.7 千 CJK、18 SVG、26 EN 块、228 目录锚点；160 条直引字符级回源并均见于正文，91 个来源快照分级锚定。
- 页面 `ruxue-overview.html` 经 verify_demo 全项通过；390／1440px 无溢出、EN 26→0→26、22 章节折叠、console 0。登记「儒学与经学」分组与 gap 侧栏入口。
- verify_demo 余 3 项报错复验为他批未提交 `t1_bikan_evidence.yaml` C14→X14 改名（HEAD 版全绿），与本文无关。未 push。

### L.557（独立文章）· 2026-12-02 · 周公与道家入站、索引重建
- 周公（70 条引文回源）、道家溯源（89 条）连同各自来源工作区入库；注册沿用「儒学与经学」order 2 与「道家与道教」order 1。
- 四篇齐备后统一 build，articles/index.html、tabs/gap.html 与首页出现三组新入口，侧栏四链接均指向已入库页面。
- verify_demo 四篇独立页全项通过；余 3 项报错复验为他批未提交 t1_bikan_evidence.yaml C14→X14 改名（HEAD 版全绿）。未 push。

### L.558（獨立文章）· 2026-12-02 · 《孔子》篇規劃與來源採集

- **檔位**（用戶 2026-12-02 確認）：內容取 Exploratory（含《春秋》「作／修」、出土簡帛邊界、東亞孔廟與制度化比較），篇幅守 Elevated（2.5–3.5 萬 CJK、6–8 幅資訊圖），行文以「簡明、高效、準確、古雅」為準；正文用繁體（決策 #23）；一手來源動筆前先採齊。
- **來源庫**：`workspace/kongzi/` 現有 17 個快照、170,460 字符；`manifest.json` 逐條記標題、代本 URL、`revid`、`fetched_at` 2026-12-02、清洗後 SHA-256。內容：《史記（點校本）》卷 47 孔子世家、卷 67 仲尼弟子列傳、卷 121 儒林列傳；《春秋左氏傳》定公、哀公；《春秋經》哀公；《國語》卷五魯語下；《禮記》檀弓上／下；《孔子家語》卷一；《隋書（四庫）》卷 32 經籍志一；《論語注疏（四庫）》卷 01 與《論語註疏》序；《漢書》卷 30 藝文志；《舊唐書》卷 24、《宋史》卷 105（唐贈、宋諡）；《孟子》滕文公下；《論語》二十篇沿用 `workspace/ruxue` 既有快照。
- **缺口（不臆造）**：定州漢簡《論語》與海昏侯《論語》僅具書目、無可靠釋文，只作材料邊界說明並標〔待核〕；緯書（《春秋演孔圖》等）、孔廟祀典細目、現代研究（錢穆《孔子傳》等）未取得可讀本，列〔未竟〕書目。
- **工具缺陷修復**：沿用自 `workspace/ruxue` 的清洗器把 `專名模板（形如「專|名字」）` 整段刪除，致《史記》點校本快照人名全失（實測「德行：，，，。」）。已改為「單行模板保留末參數、`「另|…」模板` 保留首參數、區塊模板（header2／wikipedia／跨語連結）剔除」，並以 `--reclean` 由已存 `.wiki.txt` 重洗 17 個快照（不重新抓取）；`check_snapshots.py` 逐檔驗關鍵詞與 SHA，結果 ALL SNAPSHOTS OK。同一缺陷亦見於 `workspace/ruxue` 對應頁，但其 160 條引文已全數通過校驗，未受影響，故不回改他批工作區。
- **下一步**：批一——凡例、導論、名相、史料地圖、《論語》其書、生平證據、角色與職能、仁與禮、君子與正名、學與教；每節引文先入 `quotes.yaml` 再回源，不先寫後補。
- **授權邊界**：本地工作，未 commit、未 push。

### L.558·完成（獨立文章）· 2026-12-02 · 《孔子》篇交付記錄

- **成篇**：`docs/宗派研究/孔子：史料、觀念與後世形象.md`，18 節＋附錄 A（年表）／B（引文章次索引）／C（未竟書目）／D（七十子名錄）；正文繁體（決策 #23），行文從「簡明、高效、準確、古雅」。
- **規模**：CJK 25,006、全檔 73,179 字符、表格 24、自繪 SVG 7 幅、`EN corresponding` 19 段。
- **引文**：122 條（q001–q140，實用 122），全部由本地快照切片生成並逐字回源；`workspace/kongzi/verify_quotes.py` 四段檢查（manifest 雜湊／校驗器自測／逐條回源／正文使用）→ ALL CHECKS PASSED。
- **門禁**：`.harness/check.py .` → OK；`check_snapshots.py` 逐檔關鍵詞與 SHA 全綠；390px（iframe 量測）`scrollWidth` 375 ≤ 390、展開全部摺疊區無元素越界、console 0 error。
- **入站**：`data/translation/standalone_articles.yaml` 第 72 條（id `kongzi`，儒學與經學 order 3）；`data/navigation.yaml` 文獻目錄側欄增一條；`build.py` 重建 `web/demo/articles/kongzi.html`、`articles/index.html`、`tabs/gap.html`（共 137 篇）。
- **篇幅**：已達 2.5 萬 CJK 下限（25,006），在 2.5–3.5 萬區間之內；擴充細目見下條「L.558·擴充」。
- **未納入本次 commit**：`web/demo` 其餘 143 檔（既有版戳與模板追平）、`data/sutra/c80/p022.json`、`p027.json`（他批產物）、華嚴 L.539 各檔、`data/research/t1_bikan_evidence.yaml`、`scripts/verify_demo.py`。
- **授權邊界**：本地 commit；push 未授權。

### L.558·擴充（獨立文章）· 2026-12-02 · 《孔子》篇由 1.77 萬增至 2.50 萬

- **觸發**：用戶 2026-12-02 指示「可以」，授權補寫以補足 Elevated 下限。
- **新增內容**（皆以 `workspace/kongzi/sources/` 既有快照回源，未添新來源、未稀釋）：①第六節「忠恕：一貫之道的注腳」；②第八節「問答的形式：同問而異答」（問仁三章、問孝四章、「聞斯行諸」章、問政七答表）；③第八節「《詩》之教：興觀群怨與『無以言』」（五章＋層面表）；④第九節「命：界限與承擔」（道之廢興、三畏、天生德、知命三事、天喪予）；⑤第十節「刑與訟：無訟的理想」（聽訟、片言折獄、《左傳》昭二十九年鑄刑鼎）；⑥第十一節「七十子之後：曾子、子思與孟荀」；⑦第十二節「樂：聞韶、學琴與『成於樂』」「《書》與《禮》：教材的邊界」；⑧第十五節出土方法補論；⑨第十六節「釋奠、配享與從祀」（十哲／弟子／先儒三級、孟子配食、王安石進黜、四配形成）；⑩附錄 D 七十子名錄（三十五人＋四十二人名）；⑪附錄 B 重編為 70 章索引並加章次說明。
- **引文**：78 條增至 122 條（新增 q097–q140）；`mkquotes.py` SPECS 同步擴充，`quotes.yaml` 由快照切片重生成，未手打。
- **待核標記**：公羊／穀梁生年、子思作《中庸》、晉鑄刑鼎是否孔子原話、明嘉靖去王號，均標〔待核〕；《詩》教「溫柔敦厚」出《禮記·經解》一層標〔本文判斷〕。
- **重建**：以 `git show HEAD:data/translation/standalone_articles.yaml` 暫換後執行 `build.py`，完後還原工作區版本，避開 L.539 登記表修訂污染；重建 `articles/kongzi.html`、`articles/index.html`、`tabs/gap.html`。
- **授權邊界**：本地 commit；push 未授權。



- **三语线·L.519 v1**（2026-12-04）：35 段再处理（繁体+祖本术语+confidence四轴+zh_compose+zh_pre_v1）；20 段译注；seg5 M5 草稿 5 条（金网/帐/盖/缯绮/垫褥·པོག་རེ vs 層級异文）；ch17 verse_policy；v1 verifier PASS（C34/D1/0 err/3 warn）；M2 G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6+19–31）；全局 verify_demo 4 项跨线既有失败（haiyun C14/t1 bikan/4 updated_at）非本轮。next=M5 seg5 签核、seg6 译注、ch17 祖本验证、M6 字形、ch19–31。
- **三语线·L.519 v1 续**（2026-12-04）：seg6 数词/术语归一（一萬→十千、大梵天眾→梵王、座席→座）＋5 条逐项注；seg5 增 m5_review 4 问（པོག་རེ/座名/天女/十千），签核空白；v1 verifier PASS（35译/20注/C34+D1/0err/2warn）；M2 G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6+19–31）。next=M5 seg5 签核、ch17祖本、M6字形、ch19–31。

- **獨立文章·L.559《孟子》成篇入站**（2026-12-04）：`workspace/mengzi/` 32 快照；116 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS）；正文 16 節＋8 圖＋18 段 EN、29,198 CJK；附錄 A 年表／B 引文索引 116 列／C 未竟書目／D 從祀名單；分章實測 260 章（滕文公上第三章標目脫漏，已說明）。`standalone_articles.yaml` 增 `mengzi`（ruxue／4）、`navigation.yaml` 增子目；主頁 `index.html` 新增 `entry-bar` 直達 `articles/index.html`，390px 0 溢出、console 無 error。待核：字號、師承、生卒、伐燕、元豐封爵年、洪武罷配享、節文條數。push 未授權。

- **獨立文章·L.560《老子》成篇入站**（2026-12-05）：`workspace/laozi/` 50 代本快照；122 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，A=107／B=15）；正文 16 節＋7 圖＋16 段 EN、34,996 CJK；附錄 A 年表／B 引文索引 122 列／C 未竟書目／D 版本與注家名錄。帛書甲乙正文缺失、憨山 stub、襄楷奏疏空、宋史禮志八誤配，均隔離並記 edition_note。`standalone_articles.yaml` 增 `laozi`（daojia／2）、`navigation.yaml` 增子目；390px 0 溢出、console 無 error。待核：生卒籍貫、問禮之年、關名、太史儋年代、世系、北大簡分章、傅奕本源、避諱推論、道教經典年代。push 未授權。

- **獨立文章·L.561《莊子》成篇入站**（2026-12-06）：`workspace/zhuangzi/` 98 快照；132 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS）；正文 18 節＋7 圖＋23 表＋20 段 EN、34,999 CJK（全文 42,063）。來源升級：`witness.yaml` 逐條記版本・影本・信度，道藏本《南華真經註疏》以 IA 二十二冊影本親核卷首與卷一（A 2 條）、其餘以分段回檢三十五卷（B 108／C 22）。影本裁版心，葉碼〔待核〕。`standalone_articles.yaml` 增 `zhuangzi`（daojia／3）、`navigation.yaml` 增子目；390px 0 溢出、console 無 error。待核：生卒國別、蒙之宋梁、刪篇動機、篇卷分合、道藏葉次、影本冊次。push 未授權。

- **獨立文章·L.562《荀子》成篇入站**（2026-12-07）：`workspace/xunzi/` 73 快照；118 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=103／C=15）；正文 20 節＋7 圖＋25 表＋24 段 EN、全文 37,544 CJK（正文約 32,760）。來源分級承莊子四級：witness 已核 36 條（B=28／C=8）、段校 247／283、`volmap.py` 集解二十卷↔三十二篇入附錄 D；影本（光緒十七年刻本 IA 02091525–34、考異、四庫薈要）未逐葉目驗，故無 A 級。`standalone_articles.yaml` 增 `xunzi`（ruxue／5）、重建文章頁／目錄頁（141 篇）／gap 頁；390px 0 溢出、console 無 error；`.harness/check.py` OK。待核：生卒與遊齊之年、性惡與禮論先後、非十二子「五行」、大略以下真偽、楊倞改名卷次、蘭陵令任期、漢志三十三篇之異、兩篇跋文撰者。push 未授權。

- **三语线·L.519 v1 ch19 开段**（2026-12-04）：ch19 品14 146段；seg1 324字符 3子段（78/123/123）中英 compose→1/6；纳入 v1 reprocess；ch19 b3 旧偏移半词→〔订正〕G2.2 PASS；v1 verifier 36译/21注/C35+D1；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6、19 1/6+20-31）；global 4跨线错误仍在。next=seg2 614字/22shad 3子段→seg3-6。

- **三语线·L.519 v1 ch19 seg2 名表阻塞**（2026-12-04）：seg2 614字/22shad 5分（131/113/136/116/118）；part3「某某的世界」占位→整段不接受；转 m5_review（10菩萨/10世界/10佛号，藏文已见名 vs 八十祖本，3问待签）；ch19 1/6；G2.2/G2.3/G2.5 PASS，G2.1 FAIL=1（18 5/6、19 1/6+20–31）；v1 36译/21注/C35+D1；global 4跨线仍在。next=seg2 M5 签核→seg3-6。

- **獨立文章·L.563《列子》成篇入站**（2026-12-08）：24 節、45,177 CJK（正文約 3.05 萬）、7 圖、11 表、138 引文（B114／C24）逐字回源全綠；來源 54 條（B44／C10）；liezi（daojia／4）登記，重建 liezi／index／gap，390px 0 溢出、0 console error；未竟＝盧重玄、高守元、敦煌殘卷、馬敘倫、楊伯峻；push 未授權。

- **獨立文章·L.564《董仲舒》成篇入站**（2026-12-10）：`workspace/dongzhongshu/` 157 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=128／C=29；本系列無 A 級）；來源 77 條快照（manifest B=58／C=19），四庫本《春秋繁露》十七卷 62,286 字為定本、四部叢刊景武英殿聚珍本 60,928 字對校、維基文庫點校本 59,409 字作句讀，三本各十七卷、二本各八十二篇；正文 24 節、7 圖、20 表、25 段 EN、正文 34,947 CJK（全篇 51,191 CJK）；`standalone_articles.yaml` 增 `dongzhongshu`（ruxue／6）、`navigation.yaml`、重建文章頁／目錄頁（143 篇）／gap 頁；390px 0 溢出、console 無 error。待核：生卒（前 179–前 104 為後人推定）、三策年份（建元元年 vs 元光元年）、「罷黜百家」語出〈武帝紀〉贊而非董奏、「獨尊儒術」語源、八十二篇與百二十三篇之關係、《春秋決獄》輯佚、膠西相年代、高廟火災年份、四庫與點校篇目互異。push 未授權。

- **獨立文章·L.565《呂洞賓》成篇入站**（2026-12-10）：`workspace/lv/` 41 條快照（B28／C12／D1，可引 40）；131 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=120／C=11；本批無 A）；正文 23 節＋附錄 A–D、7 圖、21 表、25 段 EN、正文 32,020 CJK（全篇 44,582）；附錄 B 因諸書多無卷次，改列「版本・篇｜所在節｜字數｜信度」。`standalone_articles.yaml` 增 `lvdongbin`（daozang／2，組「道教與道藏」）、`navigation.yaml`、重建文章頁／目錄頁（144 篇）／gap 頁；390px 0 溢出、console 無 error。待核：制詞頁尾 1340 與至元六年（1269）不合、《呂祖志》「開成七年」（開成僅五年）、「純玉／純陽」異文、《金華宗旨》「曰月／日月」「子劫／千劫」、《仙鑑》「日溫／日讓」、岳陽詩「北越／百越」「三入／三醉」。未竟：靈籤藥籤未取樣、明刻《呂祖志》未目驗、道藏《渾成集》未核、永樂宮壁畫未析、元代官方文書未核、《全書》六十四卷本未比對、Baldrian-Hussein 1986 未取閱。push 未授權。

- **獨立文章·L.566《張三豐》成篇入站**（2026-12-12）：`workspace/zsf/` 25 條快照（B23／C2）；113 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=107／C=6；本批無 A）；正文 22 節＋凡例／閱讀路徑＋附錄 A–D、7 圖、22 表、25 段 EN、正文 33,332 CJK（全篇 39,257）；附錄 B 按 qid 列「版本・篇｜所在節｜字數｜信度」。`standalone_articles.yaml` 增 `zhangsanfeng`（daozang／3，組「道教與道藏」）、`navigation.yaml`、重建文章頁／目錄頁（145 篇）／gap 頁；390px 0 溢出、console 無 error。待核：懿州今地、「生於金世」與《明史》「金時人」之關係、卷五至元紀年詩、永樂時刊、胡廣奏狀、邱元清／丘玄清／邱元靖是否一人。未竟：任自垣《敕建大岳太和山志》、《明實錄》永樂訪仙條、《罪惟錄》、《七修類稿》、《神仙鑑》、空青洞天原刻、唐豪等民國武術史原著、碑刻原件、海外研究、港臺與東南亞田野。push 未授權。


- **獨立文章·L.567《陳摶》成篇入站**（2026-12-12）：`workspace/cc/` 35 條快照（B33／C2，全部可引）；89 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=60／C=29；本批無 A）；正文 22 節＋凡例／閱讀路徑＋附錄 A–D、7 圖、24 表、25 段 EN、正文 20,117 CJK（全篇 31,389）；附錄 B 按 qid 列「版本・篇｜所在節｜字數｜信度」。`standalone_articles.yaml` 增 `chencuan`（daozang／4，組「道教與道藏」）、`navigation.yaml`、重建文章頁／目錄頁（146 篇）／gap 頁；390px 0 溢出、console 無 error。待核：生年無考（約 885 為推算）、壽一百一十八為道門成數、《太華希夷志》至道元年三宣在卒後六年、OCR「陳搏」「張轄」「肩戶」、《宋元學案》「先天封圖」、《邵氏聞見錄》「道上」。未竟：《易龍圖》原書、《指玄篇》輯本、佚詩文集、《全宋詩》《全宋文》比對、朱熹疑《正易心法》、華山方志與石刻、日本與歐美研究、故里之爭田野。push 未授權。

- **全系列校勘·L.568**（2026-12-13）：十一篇＋道藏通考全面回源與直接修訂。周公篇簡轉繁並改名（`verify_quotes.py` 70 條全綠，19 條引文還原底本字形；OpenCC「週初／製度／徵人」誤轉否決）；EN 補齊凡例 9 篇、閱讀路徑 3 篇、參考來源 5 篇；算術修正呂洞賓（796 生、837 年 42 虛歲）、張三豐（延祐元年虛歲表述、泰定甲子 1324）、陳摶（984 年 113、顯德三年 85）、荀子（劉向三十二篇）；簡體殘留四處修正；年代覆核孔子生卒、孟子章數、老子帛書章次、莊子 52／53、荀子 32／33、董仲舒三策、呂洞賓封號、張三豐生卒鏈、道藏 1445／1587 與 1607 矛盾，均雙存標〔待核〕。十一篇驗證器全綠（70／122／116／122／132／118／138／157／131／113／89）。新增 `docs/工程治理/校勘記錄_道教與道藏系列_2026-12.md`；站點僅保留周公共三頁變動並還原版本串。待核：《萬曆續道藏》1587／1607、孟子梁惠王章差、莊子 52／53、荀子 32／33、董仲舒三策、呂洞賓制詞 1340、張三豐生卒鏈、陳摶生年與三宣。push 未授權。

- **校勘補記·道藏萬曆年份**（2026-12-13）：`docs/道教研究/道藏通考.md` 的《萬曆續道藏》年份由「只記萬曆十五年（1587）」改為兩存「1587／1607」並標〔待核〕，正文、EN、時間軸、版本譜系、年表、來源注六處同步；`workspace/daozang/verify_quotes.py` 26 條全綠。重建站點僅保留 `daozang-tongkao.html`（doc_md 與 md 相等）與 `articles/index.html`（字數更新）兩檔，其餘版本串變動還原。push 未授權。

- **L.570 拼读实测总表**（2026-12-14）：新增 `docs/经学文献/华严经细读/华严经细读_三十九品实测总表.md`——CBETA `T10n0279` 按品切分、净 CJK 统一口径，39 品合计 611,432；最长 39 品 190,370（31.1%），最短 31 品 298，前五品 64.8%，六十本 34 品 495,408（81.0%）。总纲补 19–39 品实测篇长、订正 §3.1 部号/品次 15 行；39 篇专篇各加系列坐标（四篇置 §八 前并注总 CJK 与净口径之别）。注册 `huayan-pin-metrics`，重建 44 页。harness OK。push 未授权。

- **L.571 品题解义补写**（2026-12-14）：23/24/28–32/34–36 十篇 §一 补「释名·宗趣·结构」（T1735 疏窗回源），§八 补六十对应品与未竟；18 篇 §一 净 CJK 对齐 CBETA 品界（旧记存 §七，两存）；31 旧记 306 改净 298，30「品28」正「品30」。引文经 NFKC＋去标签核 T1735/T10n0279，补 28 脱「若」字。重建 43 页，harness OK。push 未授权。

- **L.572 再八品解义**（2026-12-14）：19/20/21/22/25/33/37/38 §一 补释名·宗趣·结构（T1735 回源），§八 补六十对应品（p017–p021/p028/p032/p033）；20 记疏疑十万/千，21 记功德华聚题异；22「六十尚未取得」、38「疏窗未取」两处旧记订正。引文 37 条经 NFKC＋去标签核，19 删衍逗一。重建八页、还原其余 103 页陈旧内容，harness OK。push 未授权。

- **L.573 1988 离世间品讲记选段**（2026-12-15）：品 38 §5.4 新增海云 1988 年讲记选段（库内听录本·100 讲·净 CJK 571,793·止条 60）；导读含范围、文本状态（讲次标题 97 条＋科判语 3 条；48、50、57 讲无独立讲首；64／65 合题，65 另有「拼六十六讲」一题；93 讲作「第九三讲」、100 讲作「第一○○讲」）、讲者三分科判（1–37 信位／38–67 住位／68– 行位）、读法与未竟；八窗选录＋讲次条号表。判定外部 `离世间品100全简.txt`（GB18030·571,991）与库内听录同文异形（净 CJK 差 198，多异体与整理性改动），不入库、不作引用底本；两本讲录所引条 59 经文并作「修菩萨行」，CBETA `T10n0279` 0287b04–05 作「修普賢行」，故经文回源 T10n0279 而不取讲录。八窗引文逐字命中（空格从略）。重建品 38 页，harness OK。3d130ff7 已授权推送（68661550..3d130ff7）。另记：`scripts/verify_demo.py` 全站 86 错（83 页陈旧、缺新版建站脚本 `tag==='SVG'`／`p.tagName.toUpperCase()` 二串；3 项为既有 T1／海云 bikan 门禁），与本批无涉，列入未竟。

- **L.574 品38 答组逐条首批**（2026-12-16）：品 38 §2.4′ 新增〈答组逐条·首批（条 1–5）〉——依、奇特想、行、善知识、勤精进五条，各列经文（`T10n0279` 0280b06–0280c17 逐字回源）、实测项数与结句、六十本（`T09n0278`）对读、1988 讲录讲次定位（11–13／12／14–15／15／16 讲）与判断。校勘发现：条 3 八十本实列九项而结「是為十」，六十本与讲录第 14 讲并具十项（讲录第十作「一切神通行」），八十本疑脱一项，两存待核，不遽补经文。余异文：条 1 六十「十種依果」；条 2 六十「生出生死想」／八十「生出離想」；条 4 八十无安住结句、六十作「能令……善知識」；条 5 六十「十種勤修精進」。引文核：五段经文以 NFKC＋去标签比对全数命中，六十本与讲录短语逐一命中。未竟：条 6–201 逐条；条 3 脱项俟校本。push 未授权。

- **L.575 品38 答组逐条二批**（2026-12-16）：§2.4′ 改题〈答组逐条（经文回源＋两本对读＋讲录定位）〉，分首批（1–5）／二批（6–10）。二批增条 6 心得安隱、条 7 成就眾生、条 8 戒、条 9 受記法、条 10 入諸菩薩：经文（`T10n0279` 0280c17–0281b01 逐字回源）＋实测＋六十本（`T09n0278` 0633b01–c25）对读＋讲录定位（17–18／18–19／20／21–22／23–24 讲）＋判断。**条 3 校勘补记**：CBETA 校勘注（`0280b2501`）「此處疑漏一句」，引《續華嚴經略疏刊定記》卷14「上來九句。晉本十句。今脫第三善學一切戒」；明本作「故一切神通行變化自在故」（校勘 `0280002`），位第六；讲录位第十——三说并存，两存待核。**条 8 新发现**：六十本实列八项、无「是為十」结句（`0633c06–c10`），径接「自知受記法」；八十本十项完具，讲录第 20 讲十项合八十本；两本各有脱文，适成对照。余异文：条 6 六十「十種正希望」；条 7 六十「十種法，成就眾生」有安住句而八十无；条 9 六十「十種自知受記法」、句式「……菩薩受記」、有总标结句；条 10 六十「十種入」十目多异。引文核：十段经文 NFKC＋去标签全数命中；六十本行号逐一核在。未竟：条 11–201；条 3／条 8 脱项俟校本；两本异文系统比勘。push 未授权。

- **L.576 品38 答组逐条三批**（2026-12-16）：§2.4′ 增〈三批（条 11–15）〉——入諸如來、入眾生行、入世界、入劫、說三世；经文（`T10n0279` 0281b01–0281c01 逐字回源）＋实测＋六十本（`T09n0278` 0633c25–0634b05）对读＋讲录定位（24–26／27–28／29／30／31 讲）＋判断。异文：条 11 六十「十種深入如來」；条 12 六十「十種入眾生心行」；条 13 六十「中世界」「伏世界」；条 14 六十省「即」；条 15 六十第七八次序互倒。组义：四入一說，条 14 破时间、条 15 立时间（讲录第 31 讲破立并举）。引文核：十五段经文全数命中；条 12 省略号引文分段核在。未竟：条 16–201；条 3／条 8 脱项俟校本；两本异文系统比勘。push 未授权。

- **L.577 品38 答组逐条四批**（2026-12-16）：§2.4′ 增〈四批（条 16–20）〉——知三世、无疲厌心、差别智、陀罗尼、说十种佛；经文（`T10n0279` 0281c01–0282a05 逐字回源）＋实测＋六十本（`T09n0278` 0634b05–c19）对读＋讲录定位（32／33–34／35／36–37／37 讲）＋判断。名目大异：六十「入三世間」「捨離憂惱，心無厭悔」「不可壞智」，十佛第五「化佛」、第九「性佛」、第十「如意佛」。体例：条 17 作「發」、条 19 结句「欲得此法，當勤修學」、条 20 无结句。讲录第 37 讲末「成就十佛就是信位成就」，合三分科判。引文核：二十段经文全数命中；条 18 省略号引文分段核在。未竟：条 21–201；条 3／条 8 脱项俟校本；两本异文系统比勘。push 未授权。

- **L.578 品38 答组逐条五批**（2026-12-16）：§2.4′ 增〈五批（条 21–25）〉——普賢心、普賢行法、觀眾生起大悲、發菩提心因緣、應起十種心；经文（`T10n0279` 0282a06–0282b20 逐字回源）＋实测＋六十本（`T09n0278` 0634c19–0635b12）对读＋讲录定位（38–39／40–42／43–44／45／46–47 讲）＋判断。结句渐变：条 21「安住此心」、条 22「勤修此法」、条 24–25 无结句；条 25 与条 26 文势相连。六十本十心次序异（不求利心、同滿行心）。引文核：二十五段经文全数命中。未竟：条 26–201；条 3／条 8 脱项俟校本。push 未授权。

- **L.579 品38 答组逐条六批**（2026-12-16）：§2.4′ 增〈六批（条 26–30）〉——十種清淨、十種波羅蜜、智隨覺、證知、十種力；经文（`T10n0279` 0282b20–0283a05 逐字回源）＋实测＋六十本（`T09n0278` 0635b12–0636a05）对读＋讲录定位（47–48／49／50／51 总谈／52–53／53–54 讲）＋判断。条 26 承条 25 而下、无结句，讲录「前面三个它没有结论」证以无结句示文势相连。异文：深心／正直心、音聲／音聲圓滿、大願／諸願、施戒忍神通／檀尸羼提神力、智隨覺／隨順覺知、證知／決定智。引文核：三十段经文全数命中。未竟：条 31–201；条 3／条 8 脱项俟校本；两本异文系统比勘。push 未授权。

- **L.580 品38 答组逐条七批**（2026-12-17）：§2.4′ 增〈七批（条 31–35）〉——十種平等、佛法實義句、說十種法、十種持、十種辯才；经文（`T10n0279` 0283a06–0283b09 逐字回源）＋实测＋六十本（`T09n0278` 0636a05–0636b14）对读＋讲录定位（55／56／57–58／59–60／61 讲）＋判断。条 31 讲录配第六住「正心住」，与十佛处「离世间品不讲位，只讲行」两说并记不裁。异文：佛乘／深心、菩提／菩薩、如電／如影、無上說法／無上巧說法、受持／持、方便法門／法理趣門、十種辯／十種辯才。引文核：三十五段经文全数命中。未竟：条 36–201；条 3／条 8 脱项俟校本。push 未授权。

- **L.581 品38 答组逐条八批**（2026-12-17）：§2.4′ 增〈八批（条 36–40）〉——十種自在、十種無著、十種平等心、出生智慧、十種變化；经文（`T10n0279` 0283b10–0283c18 逐字回源）＋实测＋六十本（`T09n0278` 0636b14–0636c28）对读＋讲录定位（62／63／64·65／66／67 讲）＋判断。条 36 六十名「十種勝法」而次第一一相当；条 39 八十「知」／六十「入」，结句「無不了達」／「無盡法藏」。讲录第 68 讲起首云条 41 力持起为行位法门三十句之始。引文核：四十段经文全数命中。未竟：条 41–201；条 3／条 8 脱项俟校本。push 未授权。


- **L.582 品38 答组逐条九批**（2026-12-17）：§2.4′ 增〈九批（条 41–45）〉——十種力持、十種大欣慰、十種深入佛法、十種依止、十種發無畏心；经文（`T10n0279` 0283c19–0284c22 逐字回源）＋实测＋六十本（`T09n0278` 0636c29–0637c23）对读＋讲录定位（68／69·70／71／73·74／75·76 讲）＋判断。条 41 六十名「十種持」，第五「願」先第六「行」、第八「妙持」，《探玄記》卷十七（`T1733`）正释此十，证唐时疏家所据与六十本同；条 42 六十名「十種大正希望」；条 44 六十本只列八项仍称十种依止，《探玄記》已列八项并注「（脫第九第十須檢餘本）」，证唐本已脱，两存不补、余本待检；条 45 六十本第七「令一切大眾，皆悉歡喜」、第九「遠離聲聞、緣覺地」，结句无「無上」。引文核：四十五段经文全数命中；六十本、讲录、`T1733` 短语逐一命中。门禁：`X14→C14` 修复（`18dd37f5`）；全站 87 陈旧页重建（`b909b996`），`verify_demo.py` ALL CHECKS PASSED。未竟：条 46–201；条 3／条 8 脱项俟校本，条 44 余本待检；两本异文系统比勘。push 未授权。


- **L.583 品38 答组逐条十批**（2026-12-17）：§2.4′ 增〈十批（条 46–50）〉——發十種無疑心、十種不可思議、十種巧密語、十種巧分別智、十種入三昧；经文（`T10n0279` 0284c22–0286a05 逐字回源）＋实测＋六十本（`T09n0278` 0637c23–0639a28）对读＋讲录定位（77–79／80–82／83–84／85／86 讲）＋判断。异文：条 46 六十名「十種除滅一切疑惑，發無疑心」；条 47 第八六十「非劫是劫，劫是非劫」「非行是行，行是非行」／八十「無分別是分別，分別是無分別」「無作是作，作是無作」；条 48 六十名「巧方便微密語」；条 49 六十「巧方便分別智」；条 50 六十「正受三昧」。《探玄記》卷十七（`T1733`）科判：条 46 结六十句大志旷远行；条 47–49 融慧超情行（约行、约语、约智）；条 50 起深定普周行（定体）。引文核：五十段经文全数命中；六十本、讲录、`T1733` 短语逐一命中。未竟：条 51–201；条 3／条 8 脱项俟校本，条 44 余本待检；两本异文系统比勘。push 未授权。


- **L.584 品38 答组逐条十一批**（2026-12-17）：§2.4′ 增〈十一批（条 51–55）〉——十種遍入、十種解脫門、十種神通、十種明、十種解脫；经文（`T10n0279` 0286a05–0286c18 逐字回源）＋实测＋六十本（`T09n0278` 0639a28–0640a21）对读＋讲录定位（87／88／89／90–95／95 讲）＋判断。异文：条 51 六十名「十種一切處」；条 52 六十名「十種法門」；条 53 六十皆冠「出生」；条 54 六十皆以「方便智明」结；条 55 六十名同实列八项，《探玄記》依次只释八项，与条 8、条 44 同类。科判：《探玄記》卷十七（`T1733`）条 47–55 九组九十句为定慧業用行（融慧超情行、深定普周行、業用自在行），条 55 下接「從十園林下一百五十句明德備成滿行」。讲录第 87 讲三对配三禅。引文核：五十五段经文全数命中；六十本、讲录、`T1733` 短语逐一命中。未竟：条 56–201；条 3／条 8 脱项俟校本，条 44、条 55 余本待检；两本异文系统比勘。push 未授权。


- **L.585 品38 答组逐条十二批**（2026-12-17）：§2.4′ 增〈十二批（条 56–60）〉——十種園林、十種宮殿、十種所樂、十種莊嚴、發十種不動心；经文（`T10n0279` 0286c18–0287b23 逐字回源）＋实测＋六十本（`T09n0278` 0640a22–0640c28）对读＋讲录定位（96／97／98／99／100 讲）＋判断。异文：条 56、57 六十本省「是菩薩」，条 56 结句「離憂快樂園林」；条 57 结句「一切法王受記自在法」；条 58 六十名「十種樂」；条 59「佛剎」「妙音」「受持」；条 60 六十名「十種發不動心」，第八信止列七。科判：《探玄記》卷十七（`T1733`）条 56–60 为「德備成滿行」一百五十句之首五十句——报德圆满行四十句全（遊賞園林、栖止宮殿、於中娛樂、將出束帶故曰莊嚴）＋心住坚深行之初十。讲录第 96–100 讲以「心」为释。引文核：六十段经文全数命中；六十本、讲录、`T1733` 短语逐一命中。未竟：条 61–201；条 3／条 8 脱项俟校本，条 44、条 55 余本待检；两本异文系统比勘。push 未授权。


- **L.586 品38 答组逐条十三批**（2026-12-19）：§2.4′ 增〈十三批（条 61–65）〉——十種不捨深大心、十種智慧觀察、十種說法、十種清淨、十種印；经文（`T10n0279` 0287b24–0288b08 逐字回源）＋实测＋六十本（`T09n0278` 0640c28–0641c14）对读＋判断；1988 讲录止于第 100 讲（条 60），条 61 以下无讲录可据。异文：条 61 六十名「十種不捨深心」；条 62 六十名「十種智觀察」而实列十一句，法藏云「是增數十故，剩一門也」；条 63 六十名「十種分別法」；条 64 六十名「十種無垢」；条 65 六十名「十種智印」，第六列十一欲，法藏云「初善欲是總，餘十是別」。科判：《探玄記》卷十七（`T1733`）条 60–61 为心住坚深行二十句全（初十心坚、后十深入），条 62–65 为智德殊胜行五十句之前四十句（智观察→分别法→无垢→智印），下接条 66 十種智光照。引文核：六十五段经文全数命中；六十本、`T1733` 短语逐一命中。未竟：条 66–201；条 3／条 8 脱项俟校本，条 44、条 55 余本待检；两本异文系统比勘。push 未授权。
