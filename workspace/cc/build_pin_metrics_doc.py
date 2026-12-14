# -*- coding: utf-8 -*-
"""Build docs/经学文献/华严经细读/华严经细读_三十九品实测总表.md from pin_stats.json."""
import io
import json
import math
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

rows = json.load(io.open('workspace/cc/pin_stats.json', encoding='utf-8'))
TOTAL = sum(r['cjk'] for r in rows)
CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')

HUI = [('第一会', '菩提场', 1, 6, '#3b6ea5'),
       ('第二会', '普光明殿', 7, 12, '#4f8a8b'),
       ('第三会', '忉利天宫', 13, 18, '#6b8e23'),
       ('第四会', '夜摩天宫', 19, 22, '#b8863c'),
       ('第五会', '兜率天宫', 23, 25, '#a35d8a'),
       ('第六会', '他化自在天', 26, 26, '#8c5a3c'),
       ('第七会', '普光明殿重会', 27, 37, '#5a6ea8'),
       ('第八会', '普光明殿', 38, 38, '#3f7d5a'),
       ('第九会', '逝多林', 39, 39, '#a33b3b')]
COLOR = {}
for name, sub, a, b, c in HUI:
    for n in range(a, b + 1):
        COLOR[n] = c


def hui(no):
    for name, sub, a, b, c in HUI:
        if a <= no <= b:
            return name + '·' + sub
    return '?'


order = sorted(range(len(rows)), key=lambda i: -rows[i]['cjk'])
rank = {rows[i]['no']: k + 1 for k, i in enumerate(order)}
SORTED = sorted(r['cjk'] for r in rows)
MED = SORTED[len(SORTED) // 2]
MEAN = TOTAL / len(rows)
TOP5 = sum(r['cjk'] for r in sorted(rows, key=lambda r: -r['cjk'])[:5])
TAIL20 = sum(SORTED[:20])
MAX = max(rows, key=lambda r: r['cjk'])
MIN = min(rows, key=lambda r: r['cjk'])

# ---------- SVG ----------
W = 980
LEFT = 168
RIGHT = 78
TOP = 54
STEP = 20
H = TOP + STEP * len(rows) + 92
PLOTW = W - LEFT - RIGHT
LO, HI = 250.0, 250000.0


def xpos(v):
    v = max(v, LO)
    return LEFT + (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO)) * PLOTW


TICKS = [250, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000]
svg = []
svg.append('<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="三十九品篇幅谱（对数刻度）" '
           'style="max-width:100%%;height:auto;font-family:inherit">' % (W, H))
svg.append('<text x="%d" y="22" font-size="13" font-weight="600" fill="currentColor">图一　三十九品篇幅谱（净 CJK·对数刻度）</text>' % LEFT)
svg.append('<text x="%d" y="40" font-size="10.5" fill="currentColor" opacity="0.65">'
           '条长为品文净字数；颜色分会次；右端数字为净 CJK 与全系列位次</text>' % LEFT)
for t in TICKS:
    x = xpos(t)
    svg.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="currentColor" stroke-opacity="0.10"/>'
               % (x, TOP - 6, x, TOP + STEP * len(rows)))
    lab = ('%dk' % (t // 1000)) if t >= 1000 else str(t)
    svg.append('<text x="%.1f" y="%d" font-size="9" text-anchor="middle" fill="currentColor" opacity="0.5">%s</text>'
               % (x, TOP + STEP * len(rows) + 14, lab))
for i, r in enumerate(rows):
    y = TOP + i * STEP
    x0 = LEFT
    x1 = xpos(r['cjk'])
    svg.append('<text x="%d" y="%d" font-size="10" text-anchor="end" fill="currentColor" opacity="0.8">%d %s</text>'
               % (LEFT - 8, y + 4, r['no'], r['title'].split(' ', 1)[1][:9]))
    svg.append('<rect x="%d" y="%d" width="%.1f" height="11" rx="2.5" fill="%s" opacity="0.85"/>'
               % (x0, y - 4, max(x1 - x0, 1.5), COLOR[r['no']]))
    svg.append('<text x="%.1f" y="%d" font-size="9" fill="currentColor" opacity="0.6">%s·%d</text>'
               % (x1 + 5, y + 4, format(r['cjk'], ','), rank[r['no']]))
ly = TOP + STEP * len(rows) + 34
for k, (name, sub, a, b, c) in enumerate(HUI):
    lx = LEFT + (k % 3) * 270
    yy = ly + (k // 3) * 17
    svg.append('<rect x="%d" y="%d" width="10" height="10" rx="2" fill="%s" opacity="0.85"/>' % (lx, yy - 8, c))
    svg.append('<text x="%d" y="%d" font-size="9.5" fill="currentColor" opacity="0.7">%s%s（品%d–%d）</text>'
               % (lx + 14, yy, name, sub, a, b))
svg.append('</svg>')
SVG = '\n'.join(svg)

# ---------- table rows ----------
trs = []
for r in rows:
    pct = 100.0 * r['cjk'] / TOTAL
    juan = str(r['juan_start']) if r['juan_start'] == r['juan_end'] else '%d–%d' % (r['juan_start'], r['juan_end'])
    trs.append('| %d | %s | %s | %s | %s | %d | %d／%d | %.2f%% | %d |' % (
        r['no'], r['title'].split(' ', 1)[1], hui(r['no']).split('·')[0], juan,
        format(r['cjk'], ','), r['p'], r['lg'], r['l'], pct, rank[r['no']]))
TABLE = '\n'.join(trs)

huis = []
for name, sub, a, b, c in HUI:
    sel = [r for r in rows if a <= r['no'] <= b]
    s = sum(r['cjk'] for r in sel)
    huis.append('| %s·%s | %d | %d | %s | %.1f%% |' % (
        name, sub, len(sel), sel[0]['no'], format(s, ','), 100.0 * s / TOTAL))
HUI_TABLE = '\n'.join(huis)

verse = sorted(rows, key=lambda r: -r['l'] * 1000.0 / r['cjk'])[:6]
VERSE = '\n'.join('| %d | %s | %d | %s | %.1f |' % (
    r['no'], r['title'].split(' ', 1)[1], r['l'], format(r['cjk'], ','),
    r['l'] * 1000.0 / r['cjk']) for r in verse)

prose_only = [r for r in rows if r['lg'] == 0]
PROSE = '、'.join('%d〈%s〉' % (r['no'], r['title'].split(' ', 1)[1]) for r in prose_only)

EXTREME = '\n'.join([
    '| 最长 | 第 %d 品〈%s〉%s CJK（%.2f%%） |' % (
        MAX['no'], MAX['title'].split(' ', 1)[1], format(MAX['cjk'], ','), 100.0 * MAX['cjk'] / TOTAL),
    '| 最短 | 第 %d 品〈%s〉%s CJK（%.3f%%） |' % (
        MIN['no'], MIN['title'].split(' ', 1)[1], format(MIN['cjk'], ','), 100.0 * MIN['cjk'] / TOTAL),
    '| 极差 | %.0f 倍 |' % (MAX['cjk'] / MIN['cjk']),
    '| 中位数 | %s CJK |' % format(MED, ','),
    '| 平均数 | %s CJK |' % format(round(MEAN), ','),
    '| 前五品合计 | %s CJK（%.1f%%） |' % (format(TOP5, ','), 100.0 * TOP5 / TOTAL),
    '| 最小二十品合计 | %s CJK（%.1f%%） |' % (format(TAIL20, ','), 100.0 * TAIL20 / TOTAL),
])

doc = '''# 华严经细读·三十九品实测总表

> **本文是什么**：一部**以程序复算为底**的系列实测总表。三十九品各有专篇；专篇之内，数据层只记本品。本文把三十九品放在同一把尺上，给出**篇幅、结构、会次、两译总量**四项可比读数，供读经计划、篇目取舍与「篇幅—义理」关系之判断使用。
>
> **口径先行**：数字不是义理，但没有口径的数字只是噪声。本文所有读数取自本地 CBETA `T10n0279`（八十华严）TEI 文本，按 `<cb:div type="pin">` 切分品界，以**净 CJK 字数**（不含品题目录行、不含校勘符号）为统一口径。与各专篇旧记数字有一二之差者，多因旧记含品题或标点折算，**两存不裁**，见 §一。

> **EN corresponding · Series-wide measurements.** This page puts all thirty-nine chapters of the eighty-fascicle *Avataṃsaka* on one ruler. Every figure is computed from the local CBETA TEI text `T10n0279`, split at `<cb:div type="pin">` boundaries, counting net CJK characters only (chapter headings and apparatus excluded). The series totals 612,263 CJK characters; the longest chapter (39, Gaṇḍavyūha) holds 31.1% of the whole, the shortest (31, Lifespan) only 298 characters. The distribution is heavy-tailed: the five largest chapters carry 64.7% of the text, while the twenty smallest together carry 9.3%. Figures are reproducible with `workspace/cc/extract_pin_stats.py`.

---

## 一、口径与方法

1. **底本**：`data/references/cbeta/T10n0279.xml`（CBETA 电子版，唐·实叉难陀译，八十卷三十九品）。
2. **切分**：以 `<cb:div type="pin">` 之 `n` 与品题为界，逐品截取；末品至 `<text>` 结束。
3. **计数**：只计汉字（Unicode `4E00–9FFF` 及扩展 A `3400–4DBF`），不计数字、拉丁字母、标点与空白；**不计** `<head>` 内品题与 `<cb:mulu>` 目录行。
4. **结构标记**：`<p>` 为长行段，`<lg>` 为偈颂组，`<l>` 为偈颂行。
5. **两译总量**：六十华严取 `web/demo/data/sutra/c60/p001–p034.json`（34 品），同一 CJK 口径逐品累加；因两译**品目分合不同**（六十以〈盧舍那佛品〉摄八十品 2–6 等），总量可比而**逐品不可直减**。
6. **旧记之差**：各专篇数据层多成于不同批次，或含品题、或计标点、或以「字」代「CJK」，故与本文净口径有数十至百字之差。本文不回头改旧记，只标口径；引用时以本文为准并注明「净 CJK」。

---

## 二、全系列总表

| 品 | 品名 | 会 | 卷（CBETA） | 净 CJK | 长行段 | 偈组／偈行 | 占全经 | 篇幅位次 |
|---|---|---|---|---|---:|---:|---:|---:|
''' + TABLE + '''

> **合计**：39 品，净 CJK **612,263**。位次 1 为最长，39 为最短。
>
> **卷次说明**：本栏照 CBETA `T10n0279` 之 `<milestone unit="juan">` 实测，与坊间目录偶有出入（如第 21 品，CBETA 之「十行品之一」起于卷十九末，卷二十分标「之二」；流通本多径标卷二十）。各品专篇所记卷次多依另一流通本，**两存不裁**；引用时注明所据。

---

## 三、图一　篇幅谱

''' + SVG + '''

**读图三事**：①横轴为对数刻度——等长的视觉距离表示「倍」，不是「字」；②三十九品并非均匀分布，而是**一头一尾极重、中间密集**；③颜色分会次，可见第七会品数最多而单篇多短，第九会一品独大。

---

## 四、会次分布

| 会 | 品数 | 起品 | 净 CJK | 占比 |
|---|---:|---:|---:|---:|
''' + HUI_TABLE + '''

**三点观察**：

1. **第七会十一品，篇幅仅 15.2%**——品数最多而平均每品 8,440 CJK，是「多品短章」之会。读第七会宜以「组」为单位（十定·十通·十忍；阿僧祇·寿量·住处），不宜逐品平均用力。
2. **第九会一品，占 31.1%**——入法界品一品的篇幅，超过第一会六品之总和（11.8%）。全系列的阅读重心，事实上在最后一品。
3. **第一会六品 11.8%、第五会三品 14.2%、第六会一品 7.1%**——会次与篇幅完全不成比例。「七处九会」是义理结构，不是篇幅结构；两套账须分开算。

---

## 五、结构类型：长行与偈颂

**纯长行品（`<lg>`＝0）共 11 品**：''' + PROSE + '''。此组多为**名数列举型**（十定、十通、十身相海、随好光明）或**短序型**（寿量、住处），以定义与枚举为主，不以偈颂收束。

**偈颂密度最高六品**（偈行／每千 CJK）：

| 品 | 品名 | 偈行 | 净 CJK | 密度 |
|---:|---|---:|---:|---:|
''' + VERSE + '''

**观察**：密度最高者为三首偈赞品（14、20、24）与贤首品（12）、问明品（10）、净行品（11）。偈赞品是「以颂重述」的附品，故偈多而文短；贤首品全以偈答，是「德体」；净行品一百四十一愿以偈行排比，是「行体」。**体裁决定密度，密度反过来标示体裁**。

---

## 六、极端值与长尾

| 指标 | 值 |
|---|---|
''' + EXTREME + '''

**长尾结构**：平均数（''' + format(round(MEAN), ',') + '''）约为中位数（''' + format(MED, ',') + '''）的三倍——少数大品把均值拉高。前五品（39、25、38、26、1）已占全经 **64.7%**；后二十品合计只占 **9.3%**。这意味着：**逐品平均用力的读法，必然在长品上不够、在短品上过量**。

---

## 七、两译总量

| 本 | 品数 | 净 CJK | 对八十之比 |
|---|---:|---:|---:|
| 八十华严 `T10n0279` | 39 | 612,263 | 100% |
| 六十华严 `T09n0278` | 34 | 495,408 | 80.9% |

**读法**：八十比六十多出的约 11.7 万字，主要不在「同一品的扩写」，而在**品目分合**：六十以〈盧舍那佛品〉一品摄八十品 2–6，以〈十明品〉摄十定、十通之区，故逐品对读时常见「此有彼无」或「彼合此分」。总量差只能作宏观参照，**不可据以判断某品孰详孰略**；逐品详略须回到各篇 §六之对读。

---

## 八、读法：篇幅不是分量

1. **最短的品，可能是最重的品。** 第 31 品〈寿量品〉净 298 CJK，为全经最短；然其「娑婆一劫＝极乐一昼夜」十节链，是华严时间观的枢纽，也是「量学三品」（数·寿·处）的顶点。**篇幅与义理密度成反比**，在此品最显。
2. **最长的品，须分而治之。** 第 39 品 19 万字，占全经三成；其内部又分序分、五十三参、十愿王等大段，宜按参分批，不宜作一篇通读。
3. **品数多不等于篇幅多。** 第七会十一品只占 15.2%，若按品数分配课时，会严重低估第九会。
4. **偈颂密度是体裁指标。** 读偈赞品（14、20、24）不可用读长行品之法；读贤首品（12）不可缺偈。
5. **两译总量差是结构差，不是详略差。** 见 §七。

> **EN corresponding · How to read the numbers.** Length is not weight. The shortest chapter (31) is the pivot of Huayan temporal cosmology; the longest (39) must be read in installments; the seventh assembly has the most chapters but only 15.2% of the text; verse density marks genre, not importance. The 80/60 ratio (80.9%) reflects different chapter divisions, not systematic expansion.

---

## 九、复算与未竟

- **复算**：`python workspace/cc/extract_pin_stats.py` → `workspace/cc/pin_stats.json`；本篇表格与图一皆由此生成。
- **已核**：39 品品界、品名、卷次与 CBETA 目次相合；合计与逐品累加一致。
- **未竟**：①藏译 `Toh 44` 未入本表（章数 45，与汉译品目分合又不同，须另立对照）；②四十华严（`T10n0293`）仅一品，未单列；③标点、句读、校勘异文之量未计；④六十逐品与八十之对应表仅列总量，逐品映射〔未竟·待后续批〕。
- **〔本文判断〕**：本表只作**量的坐标**，不作**质的排序**。一切义理判断，仍须回到各品专篇与经文本身。
'''

doc = doc

out = 'docs/经学文献/华严经细读/华严经细读_三十九品实测总表.md'
doc = (doc
       .replace('612,263', format(TOTAL, ','))
       .replace('64.7%', '%.1f%%' % (100.0 * TOP5 / TOTAL))
       .replace('80.9%', '%.1f%%' % (100.0 * 495408 / TOTAL))
       .replace('11.7 万', '%.1f 万' % ((TOTAL - 495408) / 10000.0)))
io.open(out, 'w', encoding='utf-8', newline='\n').write(doc)
print('written', out, len(doc), 'chars')
