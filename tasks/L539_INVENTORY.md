# L.539 华严经拼读／通读／细读系列现状清单

> 基线日期：2026-11-29。性质：机器盘点与人工复核后的**库存基线**，不是 39 篇的质量总分，也不替代样本全文审计；2026-11-28～29 的 P22／P27／P25 试点已计入本版。
>
> 计数口径：物理行数按 `splitlines()`；CJK 按整篇 Markdown 中 U+3400–4DBF、U+4E00–9FFF、U+F900–FAFF 的码点数，含引文、表格、按语与英文块中的汉字，**不是经文净字数**；EN 按 `EN corresponding` 标记计数，只反映块数，不自动等于逐节全译。

## 一、范围与 canonical 关系

- 权威注册表：[`data/translation/standalone_articles.yaml`](../data/translation/standalone_articles.yaml)。
- 按品目拼读：`family: huayan_xidu` 且标题以“之拼读”结尾，共 **39 篇**；品次 1–39 无缺、无重，中文品次与后缀 39/39 合规，注册文档 39/39 存在，生成页 `web/demo/articles/<id>.html` 39/39 存在。
- 同 family 另有 **4 篇文档型 ancillary**：全经概览、系列总纲、第一会会读判教篇、华严经与大藏经对应研究；另有全卷、藏汉英初探、藏汉英三语对读、五十三参行历等 data-only／专门页条目。它们与 39 品分开统计。
- 仓库没有显式注册或显式题名为“通读”的华严文章。`华严经学_三十九品深度研究.md` 可作为**推断的通读／全经概览对照**，不得改称显式通读。
- `docs/经学文献/` 下按“华严经细读_第N部”命名扫描所得恰为 39 篇，与注册集一致；本清单不把 archive、scratch 或数据页冒充 canonical 文章。

## 二、39 品机器基线

| 品 | id | 行 | H2/H3 | EN 块 | EN 标题 |
|---:|---|---:|---:|---:|---|
| 1 | shizhu-miaoyan | 4,625 | 21/134 | 90 | 缺 |
| 2 | ru-lai-xian-xiang | 1,785 | 11/62 | 1 | 缺 |
| 3 | puxian-sanmei | 1,514 | 11/69 | 1 | 缺 |
| 4 | shijie-chengjiu | 1,635 | 11/76 | 1 | 缺 |
| 5 | huazang-shijie | 1,903 | 11/77 | 1 | 缺 |
| 6 | piluzhena | 1,787 | 11/72 | 1 | 缺 |
| 7 | rulai-minghao | 1,962 | 11/70 | 1 | 缺 |
| 8 | huayan-sidi-pin | 1,552 | 11/64 | 1 | 缺 |
| 9 | huayan-guangmingjue-pin | 1,781 | 11/70 | 1 | 缺 |
| 10 | huayan-wenming-pin | 2,094 | 12/66 | 1 | 缺 |
| 11 | huayan-jingxing-pin | 1,667 | 12/52 | 2 | 缺 |
| 12 | huayan-xianshou-pin | 3,334 | 12/51 | 2 | 缺 |
| 13 | huayan-shengxumishanding-pin | 1,685 | 11/69 | 1 | 缺 |
| 14 | huayan-xumidingjizan-pin | 2,209 | 11/74 | 1 | 缺 |
| 15 | huayan-shizhu-pin | 2,744 | 11/74 | 2 | 缺 |
| 16 | huayan-fanxing-pin | 2,086 | 11/60 | 2 | 与 SSOT 一致 |
| 17 | huayan-chufaxin-gongde-pin | 4,871 | 11/60 | 1 | 不一致：多 `The`（SSOT：Merits of the First Aspiration for Awakening） |
| 18 | huayan-mingfa-pin | 4,178 | 11/64 | 2 | 与 SSOT 一致 |
| 19 | huayan-shengyemotiangong-pin | 589 | 11/34 | 2 | 不一致：Rising to the Yāma Heaven→Ascending to the Palace of the Heaven of Yāma |
| 20 | huayan-yemogongzhongjizan-pin | 734 | 11/29 | 2 | 不一致：Verses in the Yāma Palace→Eulogies in the Palace of the Heaven of Yāma |
| 21 | huayan-shixing-pin | 704 | 11/26 | 2 | 与 SSOT 一致 |
| 22 | huayan-shiwujincang-pin | 693 | 11/36 | 31 | 与 SSOT 一致 |
| 23 | huayan-shengdoushuaitiangong-pin | 520 | 11/17 | 2 | 不一致：Rising to the Tushita Heaven→Ascending to the Palace of Tuṣita Heaven |
| 24 | huayan-doushuaigongzhongjizan-pin | 380 | 11/19 | 2 | 不一致：Verses in the Tushita Palace→Eulogies in the Palace of Tuṣita Heaven |
| 25 | huayan-shihuiuxiang-pin | 1,964 | 11/38 | 8 | 与 SSOT 一致 |
| 26 | huayan-shidi-pin | 1,813 | 11/35 | 2 | **品数错 Twenty-Four；品名错 The Ten Stages（SSOT：The Ten Grounds）** |
| 27 | huayan-shiding-pin | 1,181 | 11/20 | 19 | 与 SSOT 一致 |
| 28 | huayan-shitong-pin | 512 | 11/18 | 2 | 缺 |
| 29 | huayan-shiren-pin | 749 | 11/19 | 2 | 缺 |
| 30 | huayan-asamkhya-pin | 578 | 12/18 | 2 | 缺 |
| 31 | huayan-shouliang-pin | 407 | 11/19 | 2 | 缺 |
| 32 | huayan-zhuchu-pin | 441 | 11/19 | 2 | 缺 |
| 33 | huayan-fobusiyi-pin | 879 | 11/19 | 2 | 缺 |
| 34 | huayan-shishenxiang-pin | 834 | 11/18 | 2 | 缺 |
| 35 | huayan-suihao-pin | 537 | 11/18 | 2 | 缺 |
| 36 | huayan-putanxing-pin | 539 | 11/19 | 2 | 缺 |
| 37 | huayan-rlchuxian-pin | 1,241 | 11/18 | 2 | 缺 |
| 38 | huayan-lishijian-pin | 2,630 | 11/23 | 2 | 缺 |
| 39 | huayan-rufajie-pin | 10,400 | 13/97 | 2 | 缺 |
| **合计／中位** | **39** | **72,177／1,644** | — | **206** | **缺 27；与 SSOT 不一致 6；一致 6** |

结构观察：

- 39/39 恰有一个 H1；39/39 无重复 H2 文本、无未闭合代码围栏。此为格式基线，不等于标题层级合理。
- 35/39 的 EN 块不超过 2；P1、P22、P25、P27 分别有 90／31／8／19 块。P22／P27／P25 已补本轮中文实质改写对应的 EN，但块数仍不自动等于逐节全译；P1 的 90 块也是摘要、术语和重点解释。**逐节英文覆盖仍是系列级问题候选。**
- P25 已按 XML canonical 补回第二回向尾部 1,498 CJK／1,737 compact 字符缺窗，删除六组重复开章，并补入同粒度英文；后验有序覆盖 86,514/86,514 compact 字符（945 个有序匹配、0 缺口），缺窗哈希一致，长行重复组为 0。该结果只证明 canonical 有序覆盖，不证明藏汉语义、注疏归属或全篇翻译质量。
- P22 开篇另建 [`data/alignment/l539_p22_opening_alignment.json`](../data/alignment/l539_p22_opening_alignment.json)：471字符藏文窗按 shad 机械切为22单元，与汉译 P01–P02 建立15组候选关系；两语去空白覆盖分别为471／471与91／91。`source_verified=true` 只证明可回源，`semantic_alignment_verified=false` 表示人工语义审校未完成；1:n、共用单元、异序与无对应均显式保留，不改 b3／b5 对勘批 SSOT。
- 超长阈值 >3,000 行为 P1、P12、P17、P18、P39；短品阈值 <800 行有 13 品。长短差异须按体裁与底本覆盖评估，不能以行数排名质量。
- 机器所见单独 `>` 行不等同空引用。P26 有 529、P39 有 2,541，多与藏文分段有关；只有“声明汉译对照却无汉文内容”的上下文才判空窗。
- 日期链：L.539 已将 P22／P27／P25 均改为 2026-11-29（P22 因两处 EN 块标记修正、P25 因缺窗补回与状态收口于29日再次改期）；最终 build 后 39/39 品 registry→生成页日期链全量复验通过，三篇页头日期已实测一致，其他变更生成页未见日期变化。
- 未竟／陈旧状态原始候选共命中 136／51 行；P39 未竟候选 30 行，P12／P17／P18 各 8 行。该扫描同时命中校勘史、合法未竟边界与真正残留，**不是缺陷计数**；P27–P29 的 `chNone` 已由主审逐段核实为同模板问题，见审计 §3.10。

## 三、已确认的元数据与导航漂移

1. 以 `data/catalog/chapters.yaml` 的 `order`＋`title_en` 为 SSOT，全量复核 39 品 registry `title_en`：**缺 27、已有但与 SSOT 不一致 6、完全一致 6**。一致者为 P16、P18、P21、P22、P25、P27；缺项为 P1–P15、P28–P39；六处不一致如下，另列三项已结修订：
   - P17（registry L.518–519；SSOT L.159）：多冠词 `The`，SSOT 为 `Merits of the First Aspiration for Awakening`。
   - P19（registry L.551；SSOT L.177）：`Rising to the Yāma Heaven`，SSOT 为 `Ascending to the Palace of the Heaven of Yāma`。
   - P20（registry L.567；SSOT L.186）：`Verses in the Yāma Palace`，SSOT 为 `Eulogies in the Palace of the Heaven of Yāma`。
   - P22（registry L.599；SSOT L.204）：原 `The Ten Inexhaustible Treasuries` 已由 L.539 改为 `The Ten Inexhaustible Treasures`；文首英文标题同步，已结。
   - P27（registry L.647；SSOT L.249）：L.539 已补 `The Ten Concentrations`，原缺项转为一致，已结。
   - P23（registry L.933；SSOT L.213）：`Rising to the Tushita Heaven`，SSOT 为 `Ascending to the Palace of Tuṣita Heaven`。
   - P24（registry L.946；SSOT L.222）：`Verses in the Tushita Palace`，SSOT 为 `Eulogies in the Palace of Tuṣita Heaven`。
   - P25（registry L.615；SSOT L.231）：原品数 Part Twenty-Three、品名 The Ten Dedications 已由 L.539 改为 Part Twenty-Five／The Ten Transferences；文首英文标题同步，已结。
   - P26（registry L.631；SSOT L.240）：品数 Part Twenty-Four 应为 Twenty-Six；`The Ten Stages` 应为 `The Ten Grounds`。
2. [`standalone_articles.yaml:982`](../data/translation/standalone_articles.yaml#L982)：组摘要仍为“3 总纲 + 17 单品（依品次第 1→17）”，与 39 品库存不符。
3. `huayan_xidu` 的 `order_in_group` 缺 12；24、43、44 各有两条，分别由专题页与 P19、P38、P39 撞号。39 品自身的品次无缺重，**order 是导航排序字段，不是品次**。
4. P1/P39 在 Markdown 源目录相对解析时出现 20／57 个未命中；改按生成页所在目录 `web/demo/articles/` 解析后全部存在。不得据前一种口径报断链。
5. P39 的研究 JSON 为 53 卡，主文／行历页／生成子页为 54 卡；生成器读行历页内嵌数据，不读研究 JSON。两轴从 card5 起因“妙住／彌伽”拆卡而分叉，页面合计 239,590、JSON 合计 238,860，差 730；不能把任一轴统计直接当作另一轴。完整证据见 [`L539_AUDIT.md` §3.7](L539_AUDIT.md#37-p39-的-5354-卡不是同一编号轴)。
6. **P27 §2 经文回源已通过**：以 XML canonical 57 个 `<p>` 建立控制序列，与文章 §2 去空白后的 **31,139 字符全等（含标点）**。净正文为 26,981 CJK；旧 27,028 的差额 47 是编辑标题字符（重复品题 8＋卷次标题 24＋编号品题 15），旧 compact 31,186＝31,139＋47；旧 49 `<p>` 的分母未复原，已撤回。L.539 已清理这些编辑字符，并新增藏文400字符窗、汉译P01窗与文章级校验器。

## 四、总纲与完成度基线

[`华严经细读_系列总纲.md`](../docs/经学文献/华严经细读/华严经细读_系列总纲.md) 是系列入口。L.548 已把主表 P19–P39 的状态与地址翻转，旧“后21品仍待开”判断已过期；但 §3.1 和文件头仍有残留漂移：

- 文件头“最后更新”仍为 2026-10-31，§3.1 的 P22 行仍写 16,956 CJK、长行83＋偈组11，地址为空；P22 canonical 已定为卷二十一、5,333净正文 CJK、13 `<p>`、0 `<lg>`。
- §3.1 后段仍将十回向、十地、十定等部次与品次错位，P23／P24 缺独立行，P22 以后多个地址为空；应以主表现行品次重建，不能照抄旧表。
- 主表 P25／P26 的卷次与正文、registry 的 CBETA 口径不同，但总纲已声明依据“大华严寺袖珍版”，故须分列版本结构标与 CBETA 口径，不能静默覆盖。
- §3.1 的 P12 仍写 10,228 字，完整 CJK 口径主审复算为 10,229；此项尚未修复。

样本中另已直接定位 P27–P29 同模板的 `chNone`／空汉译窗与旧对应说残留、P39 的深化未竟边界。P25 的空汉译窗、缺文、重复开章与旧藏章状态已在 L.539 第二批试点修复，当前仅保留全品藏汉逐句对勘与注疏深化未竟。P28／P29 因此进入后续批量治理候选；这些线索不在本库存文件中预先裁决全文质量，完整证据见 [`L539_AUDIT.md` §3.10](L539_AUDIT.md#310-p2729-同模板残留chnone空汉译窗与旧对应说并列)。

## 五、体裁对照

| 体裁 | canonical 文档 | 机器基线 | 使用边界 |
|---|---|---:|---|
| 推断的通读／全经概览 | [`华严经学_三十九品深度研究.md`](../docs/经学文献/华严经学_三十九品深度研究.md) | 483 行；EN 0 | 只作全经概览对照，不擅称显式通读 |
| 显式会读／判教细读 | [`第一会_菩提场会读判教篇.md`](../docs/经学文献/华严经细读/第一会_菩提场_所信因果周/华严经细读_第一会_菩提场会读判教篇.md) | 194 行；EN 2 | 作会读／判教深度篇对照，不与单品拼读强套一体模板 |

## 六、验证工具覆盖与盲区

- P1：`scripts/verify_shizhu.py`、`scripts/_audit_jingwen.py`、`scripts/verify_imagery.py` 等有专项检查；归一层存在 NFKC＋RAD，但现有 RAD 表有重复／冲突键，且部分脚本 miss 仍 exit 0，须看实际计数与成功标记。
- P2：`scripts/verify_ru_lai.py` 有专项契约、指标和引文检查，可作正向对照；仍不能替代全文语义与归属审计。
- P7、P39：没有对应的专书逐字引文回源门禁；P39 只有图像专书门禁。`verify_demo.py` 是页面／渲染 smoke test，不是 P39 经文保真证明。
- `audit_style.py`、`audit_consistency.py`、`audit_bilingual.py`、`verify_sources.py` 多为报告式检查；文件数、引文数、source-tier 或 exit 0 不能单独证明内容正确。
- `t1_quote.py` 校验的是证据 YAML 是否见于底本，不自动证明文章使用该引文的上下文与归属正确。
- 因此本批采用“机器穷举候选＋人工分类＋就近 siglum 归属复核”。任意底本命中不等于正确出处；未命中也不直接等于伪引。

## 七、复算与限制

- 本清单由机器盘点与人工复核形成。2026-11-29 版计入 P22／P27／P25 试点后的行数、H2/H3、EN 块与英文标题状态；canonical 控制值另见 `scripts/l539_canonical_controls.py`、`scripts/l539_p22_canonical.py`、`scripts/l539_p27_canonical.py`、`scripts/l539_p25_canonical.py` 及 `data/research/l539_p25_postrepair_verification.json`；P22 开篇试配见 `scripts/l539_p22_opening_alignment.py` 及其默认校验模式。生成页须在 build 后重新核对，不以清单状态替代页面实测。
- 直接引文候选由 `hy_l539_quotes.py` 生成，归一为 NFKC＋少量 RAD 兼容映射，去空白与标点后作 exact substring；语料含 T279、T278、本地 CBETA 注疏及 P1 相关原典／讲记。它只负责**穷举线索**，不把简化转写、省略号、讲者原话或藏文未命中自动判错。
- 样本审计与正文改写分开。五维三态评分口径见 [`tasks/PLAN.md:1320`](PLAN.md#L1320)；本文件不填样本分数，不把 39 品机器均值外推为全系列质量。
