# -*- coding: utf-8 -*-
"""Stage only this batch's appended paragraphs for shared log files."""
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')

PLAN = """
### L.565（獨立文章）· 2026-12-10 · 《呂洞賓》篇完成

- **成品**：docs/宗派研究/呂洞賓：內丹、劍仙與一個被追封千年的道士.md；23 節＋附錄 A–D（凡例／閱讀路徑／導論／名相／五層史料／里籍／生年與進士／《渾成集》與《呂祖志》／《太乙金華宗旨》／鍾呂丹道與《靈寶畢法》／十試／劍之三義／詩四聲／黃粱夢／岳陽三醉／南宋筆記／全真譜系／封號與宮觀／乩壇全書／籤方經／西傳／辨偽／結論）。
- **規模**：正文（p00–p21）32,020 CJK，守 Elevated 3.5 萬以內；全篇 44,582 CJK；7 幅自繪 SVG（四面相五層材料、內丹三乘十門、劍之三義、信仰地理八地、鍾呂全真譜系、封號宮觀時間軸、扶乩文本生成）；21 張表；25 段 EN corresponding。
- **引文**：131 條（B 120／C 11），本批無 A 級；verify_quotes.py 五段全綠（manifest／欄位／回源／正文使用）。附錄 B 因諸書多無卷次可繫，不設「卷」欄，改列「版本・篇｜所在節｜字數｜信度」。
- **來源**：workspace/lv/sources/ 41 條快照（B 28／C 12／D 1，可引 40；wiki_golden_flower 為 D 級不用）；維基文庫錄文經代理逐條記 revid、字數、訪問日期。
- **入站**：standalone_articles.yaml 增 lvdongbin（daozang／2，組「道教與道藏」）、navigation.yaml、articles/index.html（144 篇）、tabs/gap.html、articles/lvdongbin.html；390px 0 溢出、console 0 error。
- **待核**：《神化妙通紀》制詞頁尾「1340年正月」與至元六年（1269）不合；《呂祖志》改《枕中記》「開元七年」為「開成七年」（開成僅五年）；《仙源像傳》「純陽」與《神化妙通紀》「純玉」異文；《太乙金華宗旨》「天心居曰月中」（當作日月）、「直空子劫」（當作千劫）；《歷世真仙體道通鑑》「日溫」「日讓」為「曰」之訛；岳陽詩「北越／百越」「三入／三醉」各本異文。
- **未竟**：靈籤與藥籤文本未取樣；《呂祖志》明萬曆原刻未目驗；《渾成集》道藏影本未核；永樂宮壁畫未作圖像分析；元代封號未核《元史》；《呂祖全書》六十四卷增輯本未比對；Baldrian-Hussein 1986 未取閱。
- **授權邊界**：本地 commit；push 與發布未授權。
"""

PROGRESS = """
## 獨立文章·L.565《呂洞賓》交付（2026-12-10）

- **篇名**：〈呂洞賓：內丹、劍仙與一個被追封千年的道士〉；23 節＋附錄 A–D，正文 32,020 CJK（全篇 44,582）。
- **引文**：131 條，B 120／C 11（本批無 A）；verify_quotes.py 五段全綠（manifest／欄位／回源／正文使用）。
- **圖表**：7 幅 SVG（四面相五層材料、三乘十門、劍之三義、信仰地理八地、鍾呂全真譜系、封號宮觀時間軸、扶乩生成）；21 張表；25 段 EN corresponding。
- **來源**：workspace/lv/sources/ 41 條快照（B 28／C 12／D 1，可引 40）；維基文庫錄文經代理逐條記 revid、字數、訪問日期。
- **入站**：lvdongbin（daozang／2）已登記；目錄頁 144 篇；390px 0 溢出、console 0 error；建站後僅保留 lvdongbin／index／gap 三個頁面改動。
- **待核**：制詞頁尾 1340 與至元六年不合、開成七年不存在、「純玉／純陽」異文、《金華宗旨》「曰月」「子劫」、《仙鑑》「日溫」、岳陽詩「北越／百越」「三入／三醉」。
- **未竟**：靈籤藥籤取樣、明刻《呂祖志》影本、道藏《渾成集》、永樂宮壁畫、元代官方文書、《全書》六十四卷本、Baldrian-Hussein。
- **next**：張三豐篇；系列完成後回頭修訂前七篇引用與信度；push 未授權。
"""

LEDGER = """
- **獨立文章·L.565《呂洞賓》成篇入站**（2026-12-10）：`workspace/lv/` 41 條快照（B28／C12／D1，可引 40）；131 條引文全由切片生成並逐字回源（verify_quotes 五段 PASS，B=120／C=11；本批無 A）；正文 23 節＋附錄 A–D、7 圖、21 表、25 段 EN、正文 32,020 CJK（全篇 44,582）；附錄 B 因諸書多無卷次，改列「版本・篇｜所在節｜字數｜信度」。`standalone_articles.yaml` 增 `lvdongbin`（daozang／2，組「道教與道藏」）、`navigation.yaml`、重建文章頁／目錄頁（144 篇）／gap 頁；390px 0 溢出、console 無 error。待核：制詞頁尾 1340 與至元六年（1269）不合、《呂祖志》「開成七年」（開成僅五年）、「純玉／純陽」異文、《金華宗旨》「曰月／日月」「子劫／千劫」、《仙鑑》「日溫／日讓」、岳陽詩「北越／百越」「三入／三醉」。未竟：靈籤藥籤未取樣、明刻《呂祖志》未目驗、道藏《渾成集》未核、永樂宮壁畫未析、元代官方文書未核、《全書》六十四卷本未比對、Baldrian-Hussein 1986 未取閱。push 未授權。
"""

BLOCKS = [
    ('tasks/PLAN.md', PLAN),
    ('tasks/PROGRESS.md', PROGRESS),
    ('.harness/ledger.md', LEDGER),
]


def run(args, **kw):
    return subprocess.run(args, capture_output=True, **kw)


for path, block in BLOCKS:
    head = run(['git', 'show', 'HEAD:' + path]).stdout
    data = head.rstrip(b'\n') + b'\n' + block.encode('utf-8')
    with tempfile.NamedTemporaryFile(delete=False, suffix='.md') as fh:
        fh.write(data)
        tmp = fh.name
    h = run(['git', 'hash-object', '-w', tmp]).stdout.decode().strip()
    r = run(['git', 'update-index', '--cacheinfo', '100644,%s,%s' % (h, path)])
    print(path, h, r.returncode, r.stderr.decode()[:200])
