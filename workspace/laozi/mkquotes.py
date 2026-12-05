# -*- coding: utf-8 -*-
"""Build quotes.yaml for the Laozi article by slicing exact spans.

Each entry is (id, key, start-marker, end-marker, note).  The quote text is
copied character-for-character from the local snapshot, so the registry can
never drift into retyped-from-memory text.
"""
import hashlib
import json
import os
import re
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

SPECS = [
    # ── 王弼本經文（通行本）──────────────────────────────
    ('q001', 'laozi_wangbi_jing', '道可道，非常道，名可名，非常名', '眾妙之門。', '一章；道不可道'),
    ('q002', 'laozi_wangbi_jing', '天下皆知美之為美', '前後相隨。', '二章；有無相生'),
    ('q003', 'laozi_wangbi_jing', '是以聖人處無為之事', '是以不去。', '二章；無為之事、不言之教'),
    ('q004', 'laozi_wangbi_jing', '不尚賢', '使民心不亂。', '三章；不尚賢'),
    ('q005', 'laozi_wangbi_jing', '是以聖人之治', '則無不治。', '三章；聖人之治'),
    ('q006', 'laozi_wangbi_jing', '天地不仁，以萬物為芻狗', '不如守中。', '五章；天地不仁'),
    ('q007', 'laozi_wangbi_jing', '谷神不死', '用之不勤。', '六章；谷神玄牝'),
    ('q008', 'laozi_wangbi_jing', '天長地久', '故能成其私。', '七章；後身外身'),
    ('q009', 'laozi_wangbi_jing', '上善若水', '故幾於道。', '八章；上善若水'),
    ('q010', 'laozi_wangbi_jing', '居善地', '故無尤。', '八章；七善'),
    ('q011', 'laozi_wangbi_jing', '三十輻共一轂', '無之以為用。', '十一章；有無之用'),
    ('q012', 'laozi_wangbi_jing', '視之不見名曰夷', '是謂惚恍。', '十四章；無狀之狀'),
    ('q013', 'laozi_wangbi_jing', '致虛極', '知常曰明。', '十六章；歸根復命'),
    ('q014', 'laozi_wangbi_jing', '太上，下知有之', '我自然。', '十七章；四等之治'),
    ('q015', 'laozi_wangbi_jing', '大道廢', '有忠臣。', '十八章；仁義之起'),
    ('q016', 'laozi_wangbi_jing', '絕聖棄智', '少私寡欲。', '十九章；見素抱樸'),
    ('q017', 'laozi_wangbi_jing', '絕學無憂', '不可不畏。', '二十章；絕學無憂'),
    ('q018', 'laozi_wangbi_jing', '有物混成', '道法自然。', '二十五章；四大、道法自然'),
    ('q019', 'laozi_wangbi_jing', '知其雄', '復歸於樸。', '二十八章；知雄守雌'),
    ('q020', 'laozi_wangbi_jing', '道常無名', '知止所以不殆。', '三十二章；道常無名'),
    ('q021', 'laozi_wangbi_jing', '知人者智', '死而不亡者壽。', '三十三章；自知自勝'),
    ('q022', 'laozi_wangbi_jing', '道常無為', '天下將自定。', '三十七章；無為而無不為'),
    ('q023', 'laozi_wangbi_jing', '上德不德', '故去彼取此。', '三十八章；道德仁義禮之降'),
    ('q024', 'laozi_wangbi_jing', '反者道之動', '有生於無。', '四十章；反與弱'),
    ('q025', 'laozi_wangbi_jing', '上士聞道', '不笑不足以為道。', '四十一章；三士聞道'),
    ('q026', 'laozi_wangbi_jing', '大方無隅', '善貸且成。', '四十一章；大器晚成諸句'),
    ('q027', 'laozi_wangbi_jing', '道生一', '沖氣以為和。', '四十二章；道生萬物'),
    ('q028', 'laozi_wangbi_jing', '天下之至柔', '無為之有益。', '四十三章；至柔馳騁至堅'),
    ('q029', 'laozi_wangbi_jing', '名與身孰親', '可以長久。', '四十四章；知足知止'),
    ('q030', 'laozi_wangbi_jing', '天下有道，卻走馬以糞', '常足矣。', '四十六章；知足之足'),
    ('q031', 'laozi_wangbi_jing', '不出戶', '不為而成。', '四十七章；不出戶知天下'),
    ('q032', 'laozi_wangbi_jing', '為學日益', '無為而無不為。', '四十八章；為學與為道'),
    ('q033', 'laozi_wangbi_jing', '聖人無常心', '聖人皆孩之。', '四十九章；以百姓心為心'),
    ('q034', 'laozi_wangbi_jing', '出生入死', '以其無死地。', '五十章；善攝生'),
    ('q035', 'laozi_wangbi_jing', '道生之，德畜之，物形之', '是謂玄德。', '五十一章；道生德畜'),
    ('q036', 'laozi_wangbi_jing', '含德之厚', '和之至也。', '五十五章；赤子'),
    ('q037', 'laozi_wangbi_jing', '知者不言', '故為天下貴。', '五十六章；玄同'),
    ('q038', 'laozi_wangbi_jing', '以正治國', '我無欲而民自樸。」', '五十七章；四自'),
    ('q039', 'laozi_wangbi_jing', '其政悶悶', '其民缺缺。', '五十八章；悶悶察察'),
    ('q040', 'laozi_wangbi_jing', '禍兮福之所倚', '其無正。', '五十八章；禍福倚伏'),
    ('q041', 'laozi_wangbi_jing', '治人事天', '長生久視之道。', '五十九章；嗇與重積德'),
    ('q042', 'laozi_wangbi_jing', '治大國，若烹小鮮', '故德交歸焉。', '六十章；烹小鮮'),
    ('q043', 'laozi_wangbi_jing', '大國者下流', '大者宜為下。', '六十一章；大國下流'),
    ('q044', 'laozi_wangbi_jing', '道者萬物之奧', '故為天下貴。', '六十二章；道為萬物之奧'),
    ('q045', 'laozi_wangbi_jing', '為無為，事無事', '故終無難矣', '六十三章；圖難於易'),
    ('q046', 'laozi_wangbi_jing', '其安易持', '始於足下。', '六十四章；未兆易謀'),
    ('q047', 'laozi_wangbi_jing', '千里之行，始於足下。為者敗之', '而不敢為。', '六十四章；輔萬物之自然'),
    ('q048', 'laozi_wangbi_jing', '江海所以能為百谷王', '故天下莫能與之爭。', '六十六章；江海下百谷'),
    ('q049', 'laozi_wangbi_jing', '我有三寶', '以慈衛之。', '六十七章；三寶'),
    ('q050', 'laozi_wangbi_jing', '吾言甚易知', '被褐懷玉。', '七十章；知我者希'),
    ('q051', 'laozi_wangbi_jing', '民不畏死', '希有不傷其手矣。', '七十四章；代司殺者殺'),
    ('q052', 'laozi_wangbi_jing', '民之饑', '是賢於貴生。', '七十五章；民饑由上食稅之多'),
    ('q053', 'laozi_wangbi_jing', '人之生也柔弱', '柔弱處上。', '七十六章；柔弱處上'),
    ('q054', 'laozi_wangbi_jing', '天之道，其猶張弓與', '唯有道者。', '七十七章；損有餘補不足'),
    ('q055', 'laozi_wangbi_jing', '天下莫柔弱於水，而攻堅強者', '正言若反。', '七十八章；水與正言若反'),
    ('q056', 'laozi_wangbi_jing', '小國寡民', '不相往來。', '八十章；小國寡民'),
    ('q057', 'laozi_wangbi_jing', '信言不美', '為而不爭。', '八十一章；信言不美'),
    # ── 帛書校勘版（德篇在前，用字不同）─────────────────
    ('q058', 'laozi_boshu_jiaoben', '上德不德 是以有德', '故去彼取此', '帛書德篇第一章（38章）；「泊」「亓」照錄'),
    ('q059', 'laozi_boshu_jiaoben', '反也者 道之動也', '有生於无', '帛書第四章（40章）；作「无」'),
    ('q060', 'laozi_boshu_jiaoben', '上士聞道 堇而行之', '不足以為道', '帛書第三章（41章）；「堇」通「勤」'),
    ('q061', 'laozi_boshu_jiaoben', '小邦寡民', '不相往來', '帛書第三十章（80章）；作「小邦寡民」'),
    ('q062', 'laozi_boshu_jiaoben', '道可道也 非恆道也', '眾眇之門', '帛書第四十五章（1章）；作「非恆道」'),
    # ── 郭店楚簡（整理者釋文）──────────────────────────
    ('q063', 'guodian_laozi', '返也者，道○（动）也', '道之○（用）也。', '郭店甲組；○為整理者所加通假／隸定標記'),
    ('q064', 'guodian_laozi', '大上下智（知）又（有）之', '其即（次）○（侮）之。', '郭店丙組（17章）；「智」通「知」'),
    # ── 河上公章句（章題與注）──────────────────────────
    ('q065', 'laozi_heshang_shang_zhu', '謂經術政教之道也。', '不可稱道。', '河上公注一章；「常道」為自然生長之道'),
    ('q066', 'laozi_heshang_de_zhu', '治大國，當如居下流', '大國又宜為謙下。', '河上公注六十一章；以謙下釋大國'),
    ('q067', 'laozi_heshang_de', '治大國者若烹小鮮。', '恐其糜也。', '河上公章句第六十章「居位」；經文連注'),
    # ── 老子想爾注 ──────────────────────────────────
    ('q068', 'laozi_xianger', '一散形為氣', '常治崑崙。', '想爾注十章；一聚形為太上老君'),
    ('q069', 'laozi_xianger', '今布道誡', '即為守一矣。', '想爾注十章；守誡即守一'),
    # ── 韓非子 ──────────────────────────────────────
    ('q070', 'hanfei_jielao', '德者，内也；得者，外也。', '是以有德。」', '解老；德者得身'),
    ('q071', 'hanfei_jielao', '道者，萬物之所然也', '萬理之所稽也。', '解老；道為萬理之所稽'),
    ('q072', 'hanfei_jielao', '理者，成物之文也', '萬物各異理', '解老；理為成物之文'),
    ('q073', 'hanfei_yulao', '天下有道，無急患', '戎馬生於郊。', '喻老；卻走馬以糞'),
    # ── 淮南子 ──────────────────────────────────────
    ('q074', 'huainanzi_daoying', '太淸問於無窮子曰', '弗知精，而知之粗。', '道應訓；無窮、無為、無始三答'),
    ('q075', 'huainanzi_daoying', '道不可聞', '言而非也。', '道應訓；道不可聞見言'),
    # ── 史記 ────────────────────────────────────────
    ('q076', 'shiji_laozi', '老子者，楚苦縣厲鄉曲仁里人也', '周守藏室之史也。', '史記老子傳；姓名籍貫官職'),
    ('q077', 'shiji_laozi', '孔子適周，將問禮於老子', '其猶龍邪！', '史記老子傳；孔子問禮、猶龍之歎'),
    ('q078', 'shiji_laozi', '老子修道德', '莫知其所終。', '史記老子傳；西出關著書'),
    ('q079', 'shiji_laozi', '或曰：老萊子亦楚人也', '與孔子同時云。', '史記老子傳；老萊子一說'),
    ('q080', 'shiji_laozi', '蓋老子百有六十餘歲', '以其修道而養壽也。', '史記老子傳；壽數兩說'),
    ('q081', 'shiji_laozi', '自孔子死之後百二十九年', '世莫知其然否。', '史記老子傳；太史儋一說'),
    ('q082', 'shiji_laozi', '老子之子名宗', '因家于齊焉。', '史記老子傳；世系'),
    ('q083', 'shiji_laozi', '太史公曰：老子所貴道', '而老子深遠矣。', '史記老子傳贊'),
    ('q084', 'shiji_taishigong', '道家使人精神專一', '事少而功多。', '太史公自序；論六家要指'),
    # ── 漢書・隋書 ───────────────────────────────────
    ('q085', 'hanshu_yiwenzhi', '道家者流', '此君人南面之術也。', '漢書藝文志；道家出於史官'),
    ('q086', 'hanshu_yiwenzhi', '及放者為之', '可以為治。', '漢書藝文志；放者之弊'),
    ('q087', 'suishu_jingjizhi_3', '道者蓋爲萬物之奥', '百姓日用而不知', '隋書經籍志；道之界說（四庫本無句讀）'),
    ('q088', 'suishu_jingjizhi_3', '右七十八部合五百二十五卷', '合五百二十五卷', '隋書經籍志；道家部數卷數'),
    # ── 先秦兩漢其他 ─────────────────────────────────
    ('q089', 'liji_zengziwen', '吾聞諸老聃曰：『天子崩', '老聃云。', '禮記曾子問；孔子引老聃之言'),
    ('q090', 'zhuangzi_tianxia', '關尹、老耼聞其風而悅之', '古之博大眞人哉！', '莊子天下；關尹老聃之學'),
    ('q091', 'zhuangzi_tianxia', '老耼曰：「知其雄', '爲天下谷。」', '莊子天下；引老子二十八章'),
    ('q092', 'xunzi_tianlun', '老子有見於詘，無見於信。', '無見於信。', '荀子天論；批評老子偏於屈'),
    # ── 宗教化傳記與經典 ─────────────────────────────
    ('q093', 'laoziming', '由是世之好道者', '蟬蛻渡世。', '邊韶老子銘；好道者推衍老子'),
    ('q094', 'laoziming', '延熹八年八月甲子', '尊而祀之。', '邊韶老子銘；桓帝夢老子而祀之'),
    ('q095', 'liexianzhuan_shang', '老子姓李名耳字伯陽陳人也', '作道徳經上下二卷', '列仙傳卷上；四庫本無句讀'),
    ('q096', 'weishu_shilao', '稱太上老君', '賜汝雲中音誦新科之誡二十卷。', '魏書釋老志；太上老君授寇謙之'),
    ('q097', 'weishu_shilao', '汝宣吾新科', '而加之以服食閉練。', '魏書釋老志；清整道教之旨'),
    ('q098', 'youlongzhuan', '母氏因逍遙於李下', '由左腋而生。', '猶龍傳；李下左腋降生神話'),
    ('q099', 'taishang_hunyuan', '龍漢、延康以來', '姑氏於天皇氏焉。', '太上混元老子史略；老君歷世降生'),
    ('q100', 'qingjingjing', '老君曰：大道無形', '強名曰道。', '太上老君說常清靜經開篇'),
    ('q101', 'ganyingpian', '禍福無門', '如影隨形。', '太上感應篇開篇'),
    # ── 唐宋元明制度 ─────────────────────────────────
    ('q102', 'tanghuiyao_50', '乾封元年三月二十日', '太上元元皇帝。', '唐會要卷五十；「元元」即「玄元」，避諱改字'),
    ('q103', 'tanghuiyao_50', '至天寶二年正月十五日', '金闕元元皇帝。', '唐會要卷五十；天寶累加尊號'),
    ('q104', 'jiutangshu_liyi_4', '開元二十九年正月己丑', '每年准明經例舉送。', '舊唐書禮儀志；置玄元皇帝廟與崇玄學'),
    ('q105', 'jiutangshu_xuanzong', '二十九年春正月丁丑', '每年準明經例考試。', '舊唐書玄宗紀；崇玄學置生徒'),
    ('q106', 'jiutangshu_liyi_4', '丙申，詔：《古今人表》', '玄元皇帝升入上聖。', '舊唐書禮儀志；玄元皇帝升入上聖'),
    ('q107', 'xintangshu_xuanju', '二十九年，始置崇玄學', '亦曰道舉。', '新唐書選舉志；崇玄學與道舉'),
    ('q108', 'songshi_zhenzong', '庚午，加號太上老君混元上德皇帝。', '混元上德皇帝。', '宋史真宗紀；大中祥符六年加號'),
    ('q109', 'songshi_zhenzong', '戊申，王旦上混元上德皇帝冊寶。', '混元上德皇帝冊寶。', '宋史真宗紀；大中祥符七年上冊寶'),
    ('q110', 'yuanshi_shilao', '丘處機，登州棲霞人', '同師重陽王真人。', '元史釋老傳；全真七子'),
    ('q111', 'yuanshi_shilao', '太祖時方西征', '清心寡欲為要。', '元史釋老傳；丘處機對太祖'),
    ('q112', 'mingshi_lizhi_4', '道家以老子為師', '蓋仿釋氏而又失之者也。', '明史禮志引朱熹；三清與老子'),
    # ── 注本與批評 ───────────────────────────────────
    ('q113', 'tang_xuanzong_zhu', '昔在元聖', '啟迪來裔。', '唐玄宗御註道德真經序'),
    ('q114', 'tang_xuanzong_zhu', '道者，虛極之妙用。', '而道常無名也。', '唐玄宗註一章；道為虛極之妙用'),
    ('q115', 'ming_taizu_zhu', '道猶路也', '非常道也。', '明太祖御註一章；以路釋道'),
    ('q116', 'wangfuzhi_yan', '昔之注《老子》者', '其誣久矣', '王夫之老子衍自序；不滿舊注'),
    ('q117', 'wangfuzhi_yan', '捨其顯釋', '則誣道；', '王夫之老子衍自序；儒釋皆不可強合'),
    ('q118', 'hanshan_shang', '老氏之學，盡在於此。', '唯演此一章而已。', '憨山道德經註一章；五千言只演一章'),
    ('q119', 'zhuzi_yulei_125', '老子之學，大抵以虛靜無為', '不之問也。', '朱子語類老子門；虛靜無為之評'),
    ('q120', 'zhuzi_yulei_125', '道家之徒欲倣其所為', '莫此為甚！', '朱子語類；三清置昊天上帝之上'),
    ('q121', 'hanyu_yuandao', '老子之小仁義', '其見者小也。', '韓愈原道；老子小仁義'),
    ('q122', 'laozi_wangbi_jing', '王弼老子道德經二卷', '指歸之流也。', '王弼本附晁說之跋；王弼得老子之學'),
]


def key(s):
    return re.sub(r'[\s\u3000，。、；：！？「」『』（）〈〉《》·．,.;:!?()\[\]"\'-]', '', s)


def main():
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    out = []
    problems = []
    for qid, k, start, end, note in SPECS:
        path = os.path.join(SRC, k + '.txt')
        if not os.path.isfile(path):
            problems.append('%s SOURCE MISSING %s' % (qid, k))
            continue
        text = open(path, encoding='utf-8').read()
        i = text.find(start)
        if i < 0:
            problems.append('%s START NOT FOUND in %s: %r' % (qid, k, start))
            continue
        if text.find(start, i + 1) >= 0 and start != end:
            problems.append('%s START NOT UNIQUE in %s: %r' % (qid, k, start))
        j = text.find(end, i)
        if j < 0:
            problems.append('%s END NOT FOUND in %s: %r' % (qid, k, end))
            continue
        j += len(end)
        quote = text[i:j].strip()
        for bad in ('{{', '}}', '<', '>', 'FILE', 'frameless'):
            if bad in quote:
                problems.append('%s RESIDUE %r in quote' % (qid, bad))
        entry = manifest.get(k) or manifest[re.sub(r'_(jing|zhu)$', '', k)]
        out.append({
            'id': qid, 'key': k, 'note': note, 'quote': quote,
            'chars': len(quote),
            'sha256': hashlib.sha256(quote.encode('utf-8')).hexdigest(),
            'snapshot_revid': entry.get('revid'),
            'evidence_tier': entry.get('evidence_tier'),
        })
    out.sort(key=lambda x: x['id'])
    with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8') as f:
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)
    print('wrote %d quotes' % len(out))
    for p in problems:
        print('PROBLEM', p)
    print('problems:', len(problems))


if __name__ == '__main__':
    main()
