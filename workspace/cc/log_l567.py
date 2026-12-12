# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

PLAN = '''

### L.567（獨立文章）· 2026-12-12 · 《陳摶》篇完成

- **成品**：docs/宗派研究/陳摶：睡仙、圖書易學與一個被層層追認的隱士.md；22 節＋凡例／閱讀路徑＋附錄 A–D（四種陳摶／名相／五層材料／生卒壽數／舉進士與武當／周世宗三問／入宋墜騾／太宗朝／化形與香火／睡／相與先知／華山齋中／著述上下／圖書譜系／易龍圖／無極圖太極圖／丹法與落便宜／華山信仰地理／層累追認／現代陳摶／結語）。
- **規模**：正文（p00–p22）20,117 CJK，全篇 31,389 CJK，守 Elevated 3.3 萬以內；7 幅自繪 SVG（五層史料、生平時間軸、睡的三重讀法、譜系三版本、無極圖太極圖、華山地點與媒介、五層追認）；24 張表；25 段 EN corresponding。
- **引文**：89 條（B 60／C 29），本批無 A 級；verify_quotes.py 五段全綠（manifest／欄位／回源／正文使用）；《正易心法》3 條經繁簡轉換，verify 欄存原切片。附錄 B 按 qid 列「版本・篇｜所在節｜字數｜信度」。
- **來源**：workspace/cc/sources/ 35 條快照（B 33／C 2，全部可引）；維基文庫錄文經代理逐條記 revid、字數、訪問日期；《太華希夷志》OCR 訛字極多，按 C 級處理，只標不改。
- **入站**：standalone_articles.yaml 增 chencuan（daozang／4，組「道教與道藏」）、navigation.yaml、articles/index.html（146 篇）、tabs/gap.html、articles/chencuan.html；390px 0 溢出、console 0 error。
- **待核**：生年無考（約 885 為據太宗「年近百歲」推算）；壽一百一十八為道門成數；《太華希夷志》「至道元年」三宣在卒後六年；「陳搏」「張轄」「肩戶」等 OCR 訛字；《宋元學案》「先天封圖」；《邵氏聞見錄》「道上」。
- **未竟**：《易龍圖》原書、《指玄篇》輯本、《三峰寓言》等佚書、《全宋詩》《全宋文》比對、朱熹疑《正易心法》、華山方志與石刻、日本與歐美研究、故里之爭田野。
- **授權邊界**：本地 commit；push 與發布未授權。
'''

for path, text in [('tasks/PLAN.md', PLAN)]:
    t = open(path, encoding='utf-8').read()
    if 'L.567' in t:
        raise SystemExit('already recorded in ' + path)
    open(path, 'a', encoding='utf-8', newline='\n').write(text)

PROG = '''

## 獨立文章·L.567《陳摶》交付（2026-12-12）

- **篇名**：〈陳摶：睡仙、圖書易學與一個被層層追認的隱士〉；22 節＋凡例／閱讀路徑＋附錄 A–D，正文 20,117 CJK（全篇 31,389）。
- **引文**：89 條，B 60／C 29（本批無 A）；verify_quotes.py 五段全綠（manifest／欄位／回源／正文使用）；《正易心法》3 條繁簡轉換，verify 欄存原切片。
- **圖表**：7 幅 SVG（五層史料、生平時間軸、睡的三重讀法、譜系三版本、無極圖太極圖、華山地點與媒介、五層追認）；24 張表；25 段 EN corresponding。
- **來源**：workspace/cc/sources/ 35 條快照（B 33／C 2）；維基文庫錄文經代理逐條記 revid、字數、訪問日期；《太華希夷志》OCR 訛字按 C 級處理，只標不改。
- **入站**：chencuan（daozang／4）已登記；目錄頁 146 篇；390px 0 溢出、console 0 error；建站後僅保留 chencuan／index／gap 三個頁面改動。
- **待核**：生年推算、壽一百一十八、至道元年三宣晚於卒年、OCR 訛字、先天封圖、道上。
- **未竟**：《易龍圖》原書、《指玄篇》輯本、佚詩文集、華山方志與石刻、海外研究、故里之爭。
- **next**：全系列十篇舊文全面校勘（先呂洞賓，次張三豐、道藏通考，餘篇逐篇回源）；push 未授權。
'''

path = 'tasks/PROGRESS.md'
t = open(path, encoding='utf-8').read()
if 'L.567' in t:
    raise SystemExit('already recorded in progress')
open(path, 'a', encoding='utf-8', newline='\n').write(PROG)

LEDGER = '''

- **獨立文章·L.567《陳摶》成篇入站**（2026-12-12）：`workspace/cc/` 35 條快照（B33／C2，全部可引）；89 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=60／C=29；本批無 A）；正文 22 節＋凡例／閱讀路徑＋附錄 A–D、7 圖、24 表、25 段 EN、正文 20,117 CJK（全篇 31,389）；附錄 B 按 qid 列「版本・篇｜所在節｜字數｜信度」。`standalone_articles.yaml` 增 `chencuan`（daozang／4，組「道教與道藏」）、`navigation.yaml`、重建文章頁／目錄頁（146 篇）／gap 頁；390px 0 溢出、console 無 error。待核：生年無考（約 885 為推算）、壽一百一十八為道門成數、《太華希夷志》至道元年三宣在卒後六年、OCR「陳搏」「張轄」「肩戶」、《宋元學案》「先天封圖」、《邵氏聞見錄》「道上」。未竟：《易龍圖》原書、《指玄篇》輯本、佚詩文集、《全宋詩》《全宋文》比對、朱熹疑《正易心法》、華山方志與石刻、日本與歐美研究、故里之爭田野。push 未授權。
'''

path = '.harness/ledger.md'
t = open(path, encoding='utf-8').read()
if 'L.567' in t:
    raise SystemExit('already recorded in ledger')
open(path, 'a', encoding='utf-8', newline='\n').write(LEDGER)
print('recorded')
