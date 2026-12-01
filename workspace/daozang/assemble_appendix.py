# -*- coding: utf-8 -*-
"""Assemble appendices A/B/C into the main essay.

Idempotent: truncates the document at the "## 附錄 A" heading and re-appends.
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.join(HERE, '..', '..', 'docs', '道教研究', '道藏通考.md')

ap_a = open(os.path.join(HERE, 'out', 'appendix_a.md'), encoding='utf-8').read().strip()
ap_bc = open(os.path.join(HERE, 'appendix_bc.md'), encoding='utf-8').read().strip()

lines = ap_a.split('\n')
note = lines[0]
assert note.startswith('>'), note[:40]
body_a = '\n'.join(lines[1:]).strip()

head_a = """## 附錄 A · 正統道藏全目錄

以下一千四百四十九種（含目錄類四條，共一千四百五十三條），是依數字代本目錄逐條解析的結果。每一類可展開；書名、卷數、作者註記均照目錄原文，未作改字（空註記以「—」表示）。**這份表不是「道藏解題」**——它只告訴你「有什麼書、多少卷」，不告訴你「這本書講什麼」。要了解內容，仍須回到原書或朱越利一類的解題工具書。

%s

三洞（洞真、洞玄、洞神）各十二類俱全；四輔則不分類，直接按部排列。這一點在讀表時值得注意：**分類的粗細本身，就是編者對各部性質的判斷**——三洞是「經」，所以要按十二類細分；四輔是「輔」，所以只按部歸攏。

> **EN corresponding · Appendix A: Full Catalogue of the Zhengtong Daozang**
>
> The 1,449 titles below (1,453 entries including four catalogue items) are parsed item by item from the digital surrogate of the Ming catalogue. Each category expands; titles, fascicle counts, and author notes follow the catalogue as transcribed, without emendation (an empty note is shown as "—"). **This is not an annotated guide**: it tells you what books exist and how long they are, not what they say. All three Caverns carry the full twelve categories; the Four Supplements are unclassified and simply listed by part—a difference that itself registers the editors' judgement that the Caverns are "scripture" and the Supplements merely "support."
""" % note

head_b = """## 附錄 B · 歷代道藏目錄對照

把歷代道藏的規模排在一起，會看到一條起伏的曲線：六朝起步，唐宋擴張，金元達到頂點，明初回落，明萬曆再補。**這條曲線不是「越來越多」的直線**，中間有一次劇烈的斷裂——至元焚經。焚經之後編成的正統藏，規模反而不如元藏，這正是「劫餘」二字的具體含義。

> **EN corresponding · Appendix B: Successive Canon Catalogues Compared**
>
> Set side by side, the successive canons trace a curve that rises and falls: a Six Dynasties start, Tang–Song expansion, a Jin–Yuan peak, an early Ming contraction, and a Wanli supplement. **The curve is not a straight line of growth**: it breaks sharply at the 1281 burning, after which the Zhengtong canon is smaller than the Yuan canon—the concrete meaning of "what survived the catastrophe."
"""

head_c = """## 附錄 C · 存疑清單

正文中凡是標〔待核〕〔線索〕的地方，這裡集中列出，並注明「問題—現有材料—待考方向」。這份清單的用處，是讓後來者不必從零開始：**你可以在這裡看到別人卡在哪裡，也可以接著往下做**。

> **EN corresponding · Appendix C: Register of Open Questions**
>
> Every point flagged 〔to be verified〕 or 〔lead〕 in the main text is gathered here with "question—available material—direction for further work." Its use is to spare later researchers from starting at zero: **you can see where others were stuck, and continue from there.**
"""

tail = """*本文為「道教與道藏」系列第一篇。正文十七節、附錄三種，均以本地快照與字符級校驗為據；凡未及深考者已列入附錄 C，不作掩飾。*"""

bc = ap_bc.split('# 附錄 C', 1)
b_body = bc[0].split('\n', 1)[1].strip()
c_body = bc[1].split('\n', 1)[1].strip()

new_tail = '\n\n'.join([head_a, body_a, '---', head_b, b_body,
                        '---', head_c, c_body, '---', tail]) + '\n'

doc = open(DOC, encoding='utf-8').read()
marker = '## 附錄 A · 正統道藏全目錄'
idx = doc.find(marker)
assert idx > 0, 'appendix A heading not found'
head = doc[:idx].rstrip()
while head.endswith('---'):
    head = head[:-3].rstrip()
out = head + '\n\n---\n\n' + new_tail
while '\n\n\n' in out:
    out = out.replace('\n\n\n', '\n\n')
open(DOC, 'w', encoding='utf-8', newline='').write(out)
print('assembled; length', len(out), 'cjk', len(re.findall(r'[\u4e00-\u9fff]', out)))
