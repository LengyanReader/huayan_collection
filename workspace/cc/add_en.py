# -*- coding: utf-8 -*-
"""Insert missing EN corresponding blocks for 凡例 / 閱讀路徑 sections."""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

DOCS = 'docs/宗派研究'

INSERTIONS = {
    '孔子：史料、觀念與後世形象.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into five layers: excavated '
            'writing and early textual objects; transmitted pre-Qin and Han texts (the '
            '*Analects*, *Zuo zhuan*, *Guoyu*, *Liji*, *Mengzi*, *Xunzi*, *Shiji*, the '
            '"Treatise on Letters" of the *Hanshu*, the "Monograph on Classics" of the '
            '*Suishu*); post-Wei-Jin recensions and commentaries (the *Kongzi jiayu*, He '
            'Yan\'s *Collected Explanations*, Xing Bing\'s *Subcommentary*); and modern '
            'scholarship. The layers mark what sort of judgement each can support, not a '
            'ranking of reliability. Quotations keep the base text\'s glyphs (爲, 説, 衆, '
            '擧) and are never silently normalised; variant and simplified/traditional '
            'forms stand as found. Punctuation added to the unpunctuated Siku *Suishu* is '
            'declared in the citation, and the *Zuo zhuan*\'s middle-dot punctuation is '
            'replaced by modern marks without altering a character. Markers: 〔待核〕 for '
            'what the evidence cannot settle, 〔本文判斷〕 for the author\'s inference, '
            '〔未竟〕 for work left undone. The essay is not a full history of pre-Qin '
            'thought and passes no verdict on contemporary religious policy; unread modern '
            'studies appear only in the bibliography. Sections 1–9 treat names, sources, '
            'texts, life, roles, benevolence and ritual, the gentleman and the '
            'rectification of names, learning and teaching, and Heaven and spirits; 10 '
            'politics and order; 11–18 the disciples, the Six Classics narrative, the three '
            'accounts of the *Chunqiu*, transmission, excavated material, the later image, '
            'modern scholarship, and conclusion; Appendices A–C give the chronology, the '
            'quotation index, and the unfinished bibliography.'
        ),
    },
    '孟子：性善、仁政與士的尊嚴.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: Warring '
            'States text (the seven chapters of the *Mengzi*, edited by disciples); Qin-Han '
            'history and masters; Han-Tang commentary and catalogues; and Song-to-Qing '
            'institutions and interpretation. The layers mark the kind of judgement each '
            'can bear, not reliability. Grades: A, primary or near-primary (the plain '
            '*Mengzi* text, histories, dynastic ritual treatises, inscriptions); B, '
            'commentary, prefaces, later discussion and catalogues; C, modern scholarship, '
            'listed only where read. Quotations keep the base text\'s glyphs and are never '
            'silently normalised; punctuation added to unpunctuated Siku texts is declared '
            'in the citation, and *Mengzi* chapter markers are taken by sentence rather '
            'than by their inconsistent "===1===" forms. The *Mengzi tici* counts 261 '
            'chapters while the digital text yields 260, the difference turning on the '
            '*Liang Hui Wang*; a missing chapter heading in *Teng Wen Gong I* explains the '
            'count, and Appendix B treats it as an editorial, not a factual, discrepancy. '
            'Markers as usual; the essay is not a full history of pre-Qin Confucianism and '
            'leaves East Asian transmission, modern scholarship and excavated material to '
            'Appendix C.'
        ),
        '閱讀路徑': (
            '**EN corresponding · How to Read.** Path A gives the skeleton in thirty '
            'minutes: introduction, key terms, life and times, human nature, benevolent '
            'government, conclusion. Path B follows the thought for two hours: human '
            'nature, benevolent government, righteousness versus profit and ruler versus '
            'minister, self-cultivation and character, knowing words and loving argument, '
            'classics and history, in the order of the *Mengzi*\'s own problems rather than '
            'its chapters. Path C follows the reception for two hours: Warring States and '
            'Qin-Han criticism, Tang-Song elevation, Ming-Qing removal from the temples and '
            'the trimming of the text, the figure of Mencius\'s mother, Dai Zhen, and '
            'Appendix D. The paths answer different questions and should not be mixed.'
        ),
    },
    '老子：道、無為與一個被神化的作者.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: Warring '
            'States and Qin-Han bamboo, silk and plain texts (Guodian, Mawangdui, the '
            'Peking University Han slips, the Wang Bi and Heshang Gong recensions); Qin-Han '
            'history and masters; Han-Tang commentary and catalogues; and Tang-Song-to-Qing '
            'religion, investiture and interpretation. The layers mark the kind of judgement '
            'each can bear, not reliability. Grades A–C as elsewhere. Quotations keep each '
            'witness\'s glyphs and variant readings (Wang Bi and Heshang Gong 谷神, the silk '
            'text 浴神) and are never silently normalised, and transcription symbols such as '
            '"○（動）" are kept and explained in the citation. Punctuation added to '
            'unpunctuated Siku texts is declared. The edition note records that Wang Bi has '
            '81 chapters, Heshang Gong 37 + 44, the silk texts put *De* before *Dao* with a '
            'different chapter order, and the Guodian slips survive in three groups covering '
            'about a third of the received text; citations give chapter numbers for the '
            'received text and group or silk chapter for the others. Markers as usual; the '
            'essay is not a full history of Daoism and leaves East Asian transmission, '
            'Dunhuang manuscripts, foreign translations and modern philosophy to Appendix C.'
        ),
        '閱讀路徑': (
            '**EN corresponding · How to Read.** Path A gives the skeleton in thirty '
            'minutes: introduction, key terms, the man, the book, the Way, non-action and '
            'government, conclusion. Path B follows the thought for two hours: the Way, '
            'virtue and non-action, government, weakness and non-contention, language and '
            'knowledge, Warring States and Qin-Han reception, by problem rather than '
            'chapter. Path C follows religion and interpretation for two hours: the source '
            'map, late-Han and Wei-Jin religionisation, Tang-Song investiture and the '
            'exaltation of the text, Jin-Yuan-Ming-Qing developments, and Appendix D. The '
            'paths answer different questions and should not be mixed.'
        ),
    },
    '莊子：逍遙、齊物與一個被註疏了兩千年的人.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: plain text '
            'and scripture; history, masters and catalogues; commentary and interpretation '
            '(Guo Xiang, Cheng Xuanying, Lin Xiyi, Jiao Hong, Hanshan, Wang Fuzhi, Zhang '
            'Binglin, Wang Kaiyun); and religion and institutions. Layers mark the kind of '
            'judgement each can bear, not reliability; details are in section 2. Grades: A, '
            'facsimile collation (read character by character from the image, with edition, '
            'juan and page recorded); B, standard-edition transcription compared throughout; '
            'C, current transcription with only an approximate base; D, citation at second '
            'hand. The four grades record how a quotation was checked, not a hierarchy of '
            'authority. The Daozang *Nanhua zhenjing zhushu* was compared against the '
            'Zhengtong Daozang facsimile on Internet Archive (02092062.cn–02092083.cn, 22 '
            'volumes, 2,499 pages); the facsimile has no folio numbers, so citations stop at '
            'juan plus image page and original foliation is marked 〔待核〕. Quotations keep '
            'the base text\'s glyphs—the plain text uses 爲, 无, 眞 while commentaries use '
            '鲲, 為—and are never silently changed; unpunctuated Siku texts are quoted '
            'without added punctuation. The *Hanshu* "Treatise on Letters" gives 52 chapters '
            'while the Siku *Zhuangzi yi* appendix gives 53; both stand, flagged 〔待核〕. The '
            'essay is not a full history of Daoism and leaves excavated slips, Dunhuang '
            'manuscripts, foreign translations and modern philosophy to Appendix C.'
        ),
        '閱讀路徑': (
            '**EN corresponding · How to Read.** Path A gives the skeleton in thirty '
            'minutes: introduction, key terms, the man, the book, *Xiaoyao you*, *Qiwu lun*, '
            'conclusion. Path B follows the thought for two hours: terms, *Xiaoyao you*, '
            '*Qiwu lun*, *Yangsheng zhu* and *Renjian shi*, the inner chapters from '
            '*Dechong fu* to *Yingdi wang*, the Way and Heaven, death and life, and '
            'language, by problem rather than chapter order. Path C follows text and '
            'interpretation for two hours: the source map, the book, the outer and mixed '
            'chapters, Wei-Jin Dark Learning and Buddhist-Daoist appropriations, Song-to-Qing '
            'readings, and Appendix D. The paths answer different questions and should not '
            'be mixed.'
        ),
    },
    '荀子：性惡、禮義與一個被重估兩千年的人.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: plain text '
            'and scripture (the present thirty-two chapters); history, prefaces and '
            'catalogues; commentary and collation (Yang Liang, the Taizhou and Zuantu huzhu '
            'editions, the Shidetang edition, Lu Wenchao, Hao Yixing, Wang Niansun, Yu Yue, '
            'Wang Xianqian); and reception and criticism (Han Yu, Su Shi, Zhu Xi, Wang '
            'Zhong, late-Qing and early-Republican writers). Layers mark the kind of '
            'judgement each can bear, not reliability; details are in section 2. Grades A–D '
            'as elsewhere, but no facsimile was inspected in this batch, so the ceiling is B. '
            'The 1891 Changsha Wang *Xunzi jijie* was compared against the CADAL scan on '
            'Internet Archive (02091525.cn–02091534.cn, ten volumes), with the *Xunzi kaoyi* '
            'and Siku huiyao copies at hand. The plain text uses 爲, 偽, 羣, 彊 while the '
            '*jijie* uses 為, 僞, 群, 強; each stands. Liu Xiang\'s preface counts 322 '
            'chapters reduced to 32, the *Hanshu* catalogue lists 33, and the Siku catalogue '
            'also says 33; all three stand, flagged 〔待核〕. The essay is not a full history '
            'of pre-Qin Confucianism and leaves excavated slips, Dunhuang manuscripts, '
            'foreign translations and modern philosophy to Appendix C.'
        ),
    },
    '列子：貴虛、寓言與一個被疑了千年的書.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: plain text '
            '(the eight chapters); catalogues and prefaces (the *Hanshu*, *Suishu*, *Xin '
            'Tangshu*, *Songshi*, *Tang huiyao*, Liu Xiang\'s preface, Zhang Zhan\'s '
            'preface, the Siku catalogue); commentary and editions (Zhang Zhan, Yin '
            'Jingshun\'s phonetic gloss, Lu Chongxuan, Emperor Huizong\'s exposition, Gao '
            'Shouyuan\'s four commentaries); and authentication, Daoist canonisation and '
            'modern study (Liu Zongyuan, Gao Sisun, Zhu Xi, Gong Zizhen, Yao Jiheng, Ma '
            'Xulun, Yang Bojun). Layers mark the kind of judgement each can bear, not '
            'reliability. Grades A–D as elsewhere; no facsimile was inspected, so the ceiling '
            'is B. Because the unpunctuated Siku *Liezi* would run on, quotations use the '
            'punctuated plain eight-chapter text as reading copy and are collated character '
            'by character against the Siku unpunctuated scripture: agreement after '
            'normalising punctuation and variants is graded B, divergence C, marked in '
            'Appendix B; C means only that it does not match the Siku text verbatim, usually '
            'through variant, error or transcription difference. The plain text uses 為, 說, '
            '眾 and the Siku 爲, 説, 衆; each stands, and lacunae in the Siku text are either '
            'avoided or quoted with 〔待核〕, never supplied. The essay is not a full history '
            'of Daoism and leaves Dunhuang fragments, Japanese old manuscripts, foreign '
            'translations and modern philosophy to Appendix C.'
        ),
    },
    '董仲舒：天人、災異與一個為漢制法的儒生.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into four layers: history and '
            'the memorials (the *Hanshu* chapters on Dong Zhongshu, Emperor Wu, economic '
            'affairs, the Five Phases, letters, the Ru-lin and the omen scholars; the *Shiji* '
            'Ru-lin); the *Chunqiu fanlu* itself (the Wenyuange Siku edition in 17 juan, the '
            'Sibu congkan reprint of the Wuyingdian Juzhen edition, and the Wikisource '
            'punctuated edition); catalogues and prefaces; and later evaluation and '
            'authentication. Layers mark the kind of judgement each can bear, not '
            'reliability. Grades A–D as elsewhere; no facsimile was inspected, so the ceiling '
            'is B. Since the Siku and Sibu congkan texts are unpunctuated, quotations use the '
            'punctuated Wikisource edition as reading copy and are collated character by '
            'character against the other two in the same juan: agreement is graded B, '
            'divergence C and marked in Appendix B, where C means variant, taboo substitution '
            'or lacuna. Chapter titles and order follow the punctuated edition, with Siku '
            'differences (the order of *Wuxing xiangsheng* and *Wuxing xiangsheng* reversed, '
            '*Biren qiezhi* vs *Biren qiezhi*, *Weiren zhe tian* vs *Weiren zhe*) noted but '
            'not separately collated. The punctuated edition uses 為, 說, 眾 and the Siku 爲, '
            '説, 衆; Qing taboo substitutes 元 for 玄 and 宏 for 弘, and such divergences are '
            'graded C and explained where possible, never corrected by guess. The essay is '
            'not a full history of Han thought and leaves Dong\'s dates, the three memorials, '
            'the *Chunqiu jueyu* fragments and the Jiaoxi tenure as open questions; the '
            'legend that he invented the Three Bonds is corrected only where needed.'
        ),
    },
    '呂洞賓：內丹、劍仙與一個被追封千年的道士.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into five layers: Tang-to-Song '
            'history, gazetteers and notebooks; Yuan-Ming Daoist biography and lineage; '
            'alchemical and poetic works attributed to Lü; drama, fiction and local legend; '
            'and catalogues, authentication and modern study. Layers mark the kind of '
            'judgement each can bear, not reliability. Grades A–D as elsewhere; no facsimile '
            'was inspected, so the ceiling is B. All digital witnesses come from specific '
            'Wikisource revision pages, with revid, character count and access date recorded; '
            'the underlying edition is named in each citation. Wikisource transcriptions '
            'contain errors, gaps and template residue; quotations keep the original '
            'characters and are never silently corrected, and obvious errors are flagged '
            '〔待核〕. No memory or parallel text is passed off as the base. Glyphs are not '
            'unified: the Zhengtong Daozang system prefers 眞, 爲, 説, Qing prefaces 真, 為, '
            '說, and Wikisource sometimes 吕, 呂; the same investiture reads 純玉 in the '
            '*Shenhua miaotong ji* and 純陽 in the *Xianyuan xiangzhuan*, and both stand, as '
            'section 16 explains. Markers as usual; the essay is not a full history of '
            'Daoism, does not judge the science of inner alchemy, and does not edit the whole '
            'oracle corpus. Birth year, examination, native place, investiture dates and the '
            'authenticity of the Lü corpus are flagged in place, never forced to a verdict.'
        ),
    },
    '張三豐：邋遢、隱仙與一個被四次追認的道士.md': {
        '凡例': (
            '**EN corresponding · Conventions.** Sources fall into five layers: Ming official '
            'and private biography (the *Ming History* Fangji chapter, He Qiaoyuan\'s '
            '*Mingshan cang*); Ming notebooks and court-and-country report (Shen Defu\'s '
            '*Wanli yehuo bian*); Wudang gazetteers and geographies; Qing compilation and '
            'hagiography (Li Xiyue\'s eight-juan *Complete Works*, the *Wugen shu* '
            'exposition); and late martial-arts literature and modern study. Layers mark the '
            'kind of judgement each can bear, not reliability. Grades A–D as elsewhere; no '
            'facsimile was inspected, so the whole essay\'s ceiling is B, restated in '
            'Appendix C. Digital witnesses come from specific Wikisource revision pages with '
            'revid, character count and access date; the edition is named in each citation. '
            'The Wikisource *Mingshan cang* is entirely simplified and unpunctuated; '
            'quotations were converted and punctuated while the character sequence remains '
            'checkable, and the raw transcription is kept in `workspace/zsf/sources/`; other '
            'books in traditional form are quoted as found. Glyphs are not unified: 三丰 in '
            'the *Ming History*, *Mingshan cang* and most Qing printings, 三豐 today; '
            'likewise 三峯/三峰, 玄玄/元元, 君寶/君實, each standing as found, with their '
            'relations discussed in section 2; Qing printings prefer 眞, 爲, 説 and '
            'Wikisource 真, 為, 說. Markers as usual; the essay is not a full history of '
            'Daoism, does not adjudicate inner alchemy or taiji technique, and does not '
            'catalogue all Wudang temples and deities. Dates, native place, authorship and '
            'the lineage of the boxing are flagged in place, never forced to a verdict.'
        ),
    },
}


def process(fname, sections):
    path = os.path.join(DOCS, fname)
    t = open(path, encoding='utf-8').read()
    for prefix, en in sections.items():
        blocks = re.split(r'^## ', t, flags=re.M)
        found = False
        for idx in range(1, len(blocks)):
            b = blocks[idx]
            title = b.split('\n', 1)[0].strip()
            if title.startswith(prefix):
                if 'EN corresponding' in b:
                    print('  skip (already EN):', fname, title)
                    found = True
                    break
                body = b.rstrip('\n')
                blocks[idx] = body + '\n\n> ' + en + '\n\n'
                found = True
                break
        if not found:
            print('  !! section not found:', fname, prefix)
            continue
        t = '## '.join(blocks)
    open(path, 'w', encoding='utf-8', newline='\n').write(t)
    print('done', fname)


for fname, sections in INSERTIONS.items():
    process(fname, sections)
