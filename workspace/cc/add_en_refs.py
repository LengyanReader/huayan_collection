# -*- coding: utf-8 -*-
"""Append EN corresponding blocks to the final Sources section."""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

DOCS = 'docs/宗派研究'

EN = {
    '孔子：史料、觀念與後世形象.md': (
        '**EN corresponding · Sources and editions.** All quotations are taken from local '
        'snapshots and traced character by character; the digital witnesses and access '
        'dates are listed above, with per-file hashes in `workspace/kongzi/manifest.json`. '
        'The *Analects* is the common twenty-chapter text; the *Zuo zhuan* supplies the '
        'Jiagu meeting, the capture of the *lin*, Duke Ai\'s eulogy and the sixteenth-year '
        'entry, and the *Chunqiu* the entry on the western hunt; the *Guoyu*, *Liji* '
        'Tangong, the punctuated *Shiji* (chapters 47, 67, 121), the *Hanshu* chapter 30, '
        'the Siku *Suishu* chapter 32, the *Jiu Tangshu* chapter 24 and the *Songshi* '
        'chapter 105 supply the rest; the *Kongzi jiayu* is used as later material (C). All '
        'citations were checked at character level by `workspace/kongzi/verify_quotes.py`; '
        'glyphs are not unified and variants stand as found; the *Zuo zhuan* base '
        'punctuates with a middle dot and the Siku *Suishu* is unpunctuated, so added '
        'punctuation is declared in the citations.'
    ),
    '孟子：性善、仁政與士的尊嚴.md': (
        '**EN corresponding · Sources and editions.** All quotations come from local '
        'snapshots traced character by character, with per-file hashes in '
        '`workspace/mengzi/manifest.json`. The plain *Mengzi* is the common fourteen-chapter '
        'text (chapter references such as "Liang Hui Wang I.1"); the punctuated *Shiji* '
        'chapter 74 gives the biography and the Grand Historian\'s judgement; the *Hanshu* '
        'chapter 30, Siku *Suishu* chapter 34, *Jiu Tangshu* chapter 24, *Songshi* chapter '
        '105 and *Ming History* chapters 50 and 139 supply the institutional history; the '
        '*Mengzi zhushu* preface and chapter 1, Zhu Xi\'s *Sishu zhangju jizhu* (preface and '
        'reading method), Wang Chong\'s *Lunheng*, Han Yu\'s *Yuan Dao*, Dai Zhen\'s *Mengzi '
        'ziyi shuzheng*, Liu Xiang\'s *Lienü zhuan*, the Zou county stele, the *Xunzi* "Fei '
        'shi\'er zi" and the *Hanfeizi* "Xianxue" complete the set. All citations were '
        'checked at character level by `workspace/mengzi/verify_quotes.py`; glyphs are not '
        'unified, and punctuation added to the unpunctuated Siku *Suishu* and *Lunheng* is '
        'declared.'
    ),
    '老子：道、無為與一個被神化的作者.md': (
        '**EN corresponding · Sources and editions.** All quotations come from local '
        'snapshots traced character by character, with per-file hashes in '
        '`workspace/laozi/manifest.json`. The Wang Bi *Daodejing* (81 chapters), the '
        'Mawangdui silk collation, the Guodian slips, the Heshang Gong chapter-and-commentary, '
        'the Xiang\'er commentary and Fu Yi\'s ancient text cover the scripture and its '
        'early witnesses; the punctuated *Shiji* chapters 63 and 130, *Hanshu* chapter 30, '
        'Siku *Suishu* chapter 34, *Liji* "Zengzi wen", *Zhuangzi* "Tianxia", *Xunzi* '
        '"Tianlun", *Hanfeizi* "Jie Lao" and "Yu Lao", and *Huainanzi* "Dao Ying" cover the '
        'historical and philosophical reception; Han Yu, *Zhuzi yulei* chapter 125, the '
        '*Laozi ming*, the Siku *Liexian zhuan*, *Weishu* chapter 114, the Song *Youlong '
        'zhuan* and *Taishang hunyuan laozi shilue*, the *Qingjing jing* and *Ganying pian*, '
        'the *Tang huiyao* chapter 50, *Jiu Tangshu* chapters 24 and 9, *Xin Tangshu* '
        'chapter 44, *Songshi* chapter 8, *Yuanshi* chapter 202, *Ming History* chapter 50, '
        'and the Tang Xuanzong, Ming Taizu, Hanshan and Wang Fuzhi commentaries cover '
        'religion and interpretation. Access date 2026-12-04. All citations were checked by '
        '`workspace/laozi/verify_quotes.py`; glyphs are not unified, and punctuation added '
        'to unpunctuated Siku texts is declared. The silk text is not quoted because the '
        'digital witness swallowed its body into section labels, leaving only chapter '
        'headings; the *Hou Hanshu* Xiang Kai memorial is empty, the *Songshi* "Liji 8" is '
        'actually the Wenxuan Wang temple, and Hanshan\'s main page is a stub — all isolated '
        'and unused.'
    ),
    '莊子：逍遙、齊物與一個被註疏了兩千年的人.md': (
        '**EN corresponding · Sources and editions.** The essay registers 132 quotations: '
        '2 grade A (facsimile collation), 108 B (standard-edition transcription), 22 C '
        '(current transcription), and 0 D. Both A items are in Cheng Xuanying\'s preface to '
        'the *Nanhua zhenjing shu*; the B core is the thirty-three-chapter scripture with '
        'Guo Xiang\'s commentary, checked section by section against the thirty-five-juan '
        'Daozang *Nanhua zhenjing zhushu*; C covers histories, institutional texts, sayings '
        'and late commentators, used as an index rather than a verdict. The table above '
        'lists only the witnesses actually used; important works not listed fall outside '
        'this essay\'s evidential chain. Hashes are in `workspace/zhuangzi/manifest.json`. '
        'Glyphs are not unified and variants stand as found; the Daozang facsimile lacks '
        'folio numbers, so citations give juan plus image page and original foliation is '
        'marked 〔待核〕.'
    ),
    '荀子：性惡、禮義與一個被重估兩千年的人.md': (
        '**EN corresponding · Sources and editions.** Materials fall into four groups under '
        'the four grades. All web material was accessed on 2026-12-07 (+08:00); per-item '
        'revids and hashes are in `workspace/xunzi/manifest.json`. Group one, plain text '
        '(B): the thirty-two-chapter *Xunzi* in the Wikisource Yang Liang text with '
        'commentary removed, used as quotation witness and checked against the 1891 '
        '*Jijie*; Wang Xianqian\'s *Xunzi jijie* in the 1891 Changsha edition, including the '
        'prefaces, examples, Liu Xiang\'s catalogue and the twenty-juan text. Group two, '
        'history and catalogues (B/C): *Shiji* chapters 74 and 87, *Zhanguo ce* chapter 14, '
        'Liu Xiang\'s preface (B), *Hanshu* chapter 30 (C), *Yantie lun* chapter 4 (C). '
        'Group three, commentary and collation (B): Yang Liang\'s preface, the Siku '
        'catalogue chapter 91, Wang Xianqian\'s prefaces, and the Internet Archive scans of '
        'the *Jijie* (02091525.cn–02091534.cn), the *Xunzi kaoyi* (02091524.cn) and the '
        'Siku huiyao copies (06072284.cn, 06082259.cn, 06082260.cn), downloaded but not '
        'inspected leaf by leaf, hence not graded A〔未竟〕. Group four, reception (C): Han '
        'Yu, Su Shi, *Zhuzi yulei* chapter 137, Wang Zhong. Quotations keep each witness\'s '
        'glyphs (為/爲, 說/説, 強/彊); where Wikisource names no base edition the text is at '
        'most a B witness, never an A facsimile; long sentences split by Yang Liang\'s '
        'interlinear commentary can fall short of full segment-collation, which is a '
        'segmentation issue rather than evidence of a variant〔待核〕.'
    ),
}

for fname, en in EN.items():
    path = os.path.join(DOCS, fname)
    t = open(path, encoding='utf-8').read()
    if 'EN corresponding · Sources and editions' in t:
        print('skip', fname)
        continue
    if '## 參考來源與版本說明' not in t:
        print('!! no sources section:', fname)
        continue
    t = t.rstrip('\n') + '\n\n> ' + en + '\n'
    open(path, 'w', encoding='utf-8', newline='\n').write(t)
    print('appended', fname)
