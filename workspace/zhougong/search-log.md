# 周公来源检索与排除日志

访问日期：2026-11-30（UTC+8）。本日志记录抓取结果，不把“访问成功”等同于“内容可用”。

## 数字传世文本

- 维基文库 Special:Export 批量抓取，保存 wiki 原文、清洗 TXT、revid、page_id 与 SHA-256。
- 《逸周书》单篇页 MISS，改抓卷四至卷七，成功；主页仅目录，隔离。
- 《周礼》主页仅目录，隔离；保留天官、春官、冬官三卷。
- 《金縢》混合传世本与清华简转录，机械拆为 received（B，可引）与 tsinghua（A_candidate，隔离）。
- 《诗经·閟宫》清洗后大量缺字，隔离。
- 《荀子》《国语》标题不匹配，改用《儒效篇》《君道篇》《国语/卷01》。
- 《左传·宣公》快照完整至宣公十八年，但无太史克论礼段；相关文字只见梁涛、何磊文章转引，不伪称已直核《左传》原页。
- 柳宗元《封建论》抓到的卷页仅存篇目，无正文；`fengjianlun` 已隔离，本文不使用其正文引文。

## 外部来源

| key | 结果 | 使用决定 |
|---|---|---|
| hezun_qingtan | 北京清华艺术博物馆页 120 秒超时 | 未归档、未引用 |
| hezun_shanghai_museum | 成功 | 仅引馆方说明，A_museum_excerpt |
| dayuding_national_museum | 成功 | 馆方概述，不直录金文 |
| shiqiangpan_neac | 成功 | 王世／家族世系例证 |
| lingfangyi_cass | 成功 | 令方彝断代与“明公”争议 |
| luogao_lingfangyi_nccu | PDF 成功，30 页 | 顾海亮新解；作者自承缺直接明证 |
| wuyi_pines_kern | PDF 成功，36 页 | Pines 晚出说与《无逸》结构 |
| wuyi_ihp | PDF 成功，70 页 | 虞万里今古文、错简与商王对应 |
| hezun_dongshan | PDF 成功，12 页 | 董珊释读与康王说 |
| jinyuxiaoniu_jiangyubin | 成功 | 金小牛释读争议 |
| tsinghua_jinteng_official | 成功 | 清华简整理背景，不作简文来源 |
| liyue_guochangbao | 成功 | 过常宝礼乐生成论，D |
| liyue_gmw | 成功 | 梁涛、何磊“制礼作刑”说，D |
| lizhi_yangchaoming | HTTP 成功但正文为空 | 未入 manifest、不引用 |

PDF 提取出现 `Ignoring padding error: Invalid padding bytes.`，四份仍有文本层；该警告只提示提取限制，不是质量通过证明。董珊、虞万里文本中的古文字与表格不能由 TXT 完整恢复，故不据图版作定论。

## 负面证据

- 在本次 60 条来源的本地快照中，没有把清华简转录、目录页、缺字页与无正文页用于直接引文。
- “何尊铭文没有周公”仅指董珊文中所释铭文片段与本次可见材料，不声称穷尽全部商周金文。
- 《左传·宣公》不含太史克段，是本次页面事实；不等于《左传》无此段，更不等于该段不存在。
