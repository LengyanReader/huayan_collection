# -*- coding: utf-8 -*-
"""Build quotes.yaml for the Zhuangzi article by slicing exact spans.

Each entry is (id, key, start-marker, end-marker, note).  Quote text is copied
character-for-character from the local snapshot; variant glyphs (无/無、爲/為)
are matched through a normalisation map but the emitted text keeps the
snapshot's own glyphs.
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
    # ── 逍遙遊 ───────────────────────────────────────────
    ('q001', 'zz_01_xiaoyao', '北冥有魚，其名爲鯤', '天池也。', '逍遙遊；鯤鵬之喻'),
    ('q002', 'zz_01_xiaoyao', '鵬之徙於南冥也，水擊三千里', '去以六月息者也。', '逍遙遊；齊諧之言'),
    ('q003', 'zz_01_xiaoyao', '小知不及大知，小年不及大年。', '小年不及大年。', '逍遙遊；小大之辯'),
    ('q004', 'zz_01_xiaoyao', '故夫知效一官', '其自視也，亦若此矣', '逍遙遊；四等之知'),
    ('q005', 'zz_01_xiaoyao', '且舉世而譽之，而不加勸', '斯已矣。', '逍遙遊；宋榮子定內外之分'),
    ('q006', 'zz_01_xiaoyao', '夫列子御風而行', '猶有所待者也。', '逍遙遊；列子猶有待'),
    ('q007', 'zz_01_xiaoyao', '若夫乘天地之正', '聖人无名。', '逍遙遊；无待而遊'),
    ('q008', 'zz_01_xiaoyao', '庖人雖不治庖，尸祝不越樽俎而代之矣。', '尸祝不越樽俎而代之矣。', '逍遙遊；許由不受堯讓'),
    ('q009', 'zz_01_xiaoyao', '今子有大樹，患其无用', '安所困苦哉？', '逍遙遊；无用之用'),
    # ── 齊物論 ───────────────────────────────────────────
    ('q010', 'zz_02_qiwu', '形固可使如槁木', '今者吾喪我，汝知之乎？', '齊物論；吾喪我'),
    ('q011', 'zz_02_qiwu', '夫大塊噫氣，其名爲風。', '其名爲風。', '齊物論；天籟之端'),
    ('q012', 'zz_02_qiwu', '大知閑閑，小知閒閒', '其覺也形開', '齊物論；知與形'),
    ('q013', 'zz_02_qiwu', '道惡乎隱而有真僞', '道惡乎往而不存', '齊物論；道隱於小成'),
    ('q014', 'zz_02_qiwu', '物無非彼，物無非是', '是亦因彼。', '齊物論；彼是相因'),
    ('q015', 'zz_02_qiwu', '樞始得其環中，以應无窮。', '以應无窮。', '齊物論；環中'),
    ('q016', 'zz_02_qiwu', '以指喻指之非指', '萬物，一馬也。', '齊物論；天地一指、萬物一馬'),
    ('q017', 'zz_02_qiwu', '天下莫大於秋豪之末', '萬物與我爲一。', '齊物論；齊小大（「（而）」為整理者校補）'),
    ('q018', 'zz_02_qiwu', '旣已爲一矣', '因是已。', '齊物論；一與言'),
    ('q019', 'zz_02_qiwu', '昔者莊周夢爲胡蝶', '此之謂物化。', '齊物論；莊周夢蝶'),
    # ── 養生主 ───────────────────────────────────────────
    ('q020', 'zz_03_yangsheng', '吾生也有涯，而知也无涯。', '而知也无涯。', '養生主；生有涯知无涯'),
    ('q021', 'zz_03_yangsheng', '庖丁爲文惠君解牛', '乃中經首之會。', '養生主；庖丁解牛'),
    ('q022', 'zz_03_yangsheng', '臣以神遇而不以目視', '而況大軱乎？', '養生主；依乎天理'),
    ('q023', 'zz_03_yangsheng', '彼節者有閒，而刀刃者无厚', '若新發於硎。', '養生主；以无厚入有閒'),
    ('q024', 'zz_03_yangsheng', '澤雉十步一啄，百步一飲', '神雖王，不善也。', '養生主；澤雉之喻'),
    ('q025', 'zz_03_yangsheng', '指窮於爲薪，火傳也', '不知其盡也。', '養生主；薪盡火傳'),
    # ── 人間世 ───────────────────────────────────────────
    ('q026', 'zz_04_renjianshi', '回曰：「敢問心齋', '虛者，心齋也。', '人間世；心齋'),
    ('q027', 'zz_04_renjianshi', '若一志，无聽之以耳而聽之以心', '而聽之以氣。', '人間世；聽之以氣'),
    ('q028', 'zz_04_renjianshi', '且夫乘物以遊心', '至矣，何作爲報也？', '人間世；乘物遊心'),
    ('q029', 'zz_04_renjianshi', '山木，自寇也', '桂可食，故伐之。', '人間世；材與不材'),
    # ── 德充符 ───────────────────────────────────────────
    ('q030', 'zz_05_dechongfu', '死生亦大矣，而不得與之變', '亦將不與之遺', '德充符；死生不變'),
    ('q031', 'zz_05_dechongfu', '故德有所長，而形有所忘', '此謂誠忘。', '德充符；德長形忘'),
    ('q032', 'zz_05_dechongfu', '道與之貌，天與之形', '惡得不謂之人？', '德充符；道貌天形'),
    # ── 大宗師 ───────────────────────────────────────────
    ('q033', 'zz_06_dazongshi', '知天之所爲，知人之所爲者，至矣！', '至矣！', '大宗師；天人之分'),
    ('q034', 'zz_06_dazongshi', '且有眞人', '而後有眞知。', '大宗師；真人真知'),
    ('q035', 'zz_06_dazongshi', '古之眞人，不知悅生，不知惡死', '不以人助天', '大宗師；真人生死'),
    ('q036', 'zz_06_dazongshi', '泉涸，魚相與處於陸', '不如相忘於江湖。', '大宗師；相濡以沫'),
    ('q037', 'zz_06_dazongshi', '夫道，有情有信，无爲无形', '自古以固存', '大宗師；道之自本自根'),
    ('q038', 'zz_06_dazongshi', '墮枝體，黜聰明', '此謂坐忘。', '大宗師；坐忘'),
    # ── 應帝王 ───────────────────────────────────────────
    ('q039', 'zz_07_yingdiwang', '汝遊心於淡，合氣於漠', '而天下治矣。', '應帝王；遊心於淡'),
    ('q040', 'zz_07_yingdiwang', '南海之帝爲儵，北海之帝爲忽', '七日而渾沌死。', '應帝王；渾沌之死'),
    # ── 外篇：駢拇至繕性 ─────────────────────────────────
    ('q041', 'zz_08_pianmu', '駢拇枝指，出乎性哉', '而侈於德', '駢拇；駢拇枝指出乎性'),
    ('q042', 'zz_09_mati', '馬，蹄可以踐霜雪', '毛可以禦風寒', '馬蹄；馬之真性'),
    ('q043', 'zz_10_quqie', '將爲胠篋探囊發匱之盜而爲守備', '則負匱揭篋擔囊而趨', '胠篋；為盜守備'),
    ('q044', 'zz_10_quqie', '彼竊鉤者誅，竊國者爲諸侯', '則是非竊仁義聖知邪？', '胠篋；竊鉤竊國'),
    ('q045', 'zz_11_zaiyou', '聞在宥天下，不聞治天下也。', '不聞治天下也。', '在宥；在宥天下'),
    ('q046', 'zz_12_tiandi', '天地雖大', '其化均也', '天地；天地之化'),
    ('q047', 'zz_13_tiandao', '天道運而无所積，故萬物成', '故萬物成。', '天道；天道運而无積'),
    ('q048', 'zz_14_tianyun', '天其運乎？地其處乎？', '地其處乎？', '天運；天運地處'),
    ('q049', 'zz_15_keyi', '刻意尚行，離世異俗', '此山谷之士，非世之人', '刻意；山谷之士'),
    ('q050', 'zz_16_shanxing', '繕性於俗，俗學以求復其初', '謂之蔽蒙之民。', '繕性；繕性於俗學'),
    # ── 秋水至知北遊 ─────────────────────────────────────
    ('q051', 'zz_17_qiushui', '秋水時至，百川灌河', '不辯牛馬', '秋水；百川灌河'),
    ('q052', 'zz_17_qiushui', '井蛙不可以語於海者，拘於墟也', '篤於時也。', '秋水；井蛙夏蟲'),
    ('q053', 'zz_17_qiushui', '自以比形於天地', '猶小石小木之在大山也', '秋水；小石小木'),
    ('q054', 'zz_17_qiushui', '計中國之在海內，不似稊米之在大倉乎？', '之在大倉乎？', '秋水；稊米大倉'),
    ('q055', 'zz_17_qiushui', '知道者必達於理', '明於權者不以物害己。', '秋水；達理明權'),
    ('q056', 'zz_17_qiushui', '莊子與惠子遊於濠梁之上', '是魚樂也。', '秋水；濠梁之辯'),
    ('q057', 'zz_18_zhile', '莊子妻死，惠子弔之', '鼔盆而歌。', '至樂；鼓盆而歌'),
    ('q058', 'zz_19_dasheng', '梓慶削木爲鐻', '則以天合天。', '達生；梓慶削鐻'),
    ('q059', 'zz_20_shanmu', '君子之交淡若水', '小人甘以絕。', '山木；君子之交'),
    ('q060', 'zz_28_rangwang', '日出而作，日入而息', '而心意自得。', '讓王；日出而作'),
    ('q061', 'zz_22_zhibeiyou', '東郭子問於莊子曰', '在屎溺。', '知北遊；道在屎溺'),
    ('q062', 'zz_23_gengsangchu', '宇泰定者，發乎天光。', '發乎天光。', '庚桑楚；宇泰定'),
    # ── 雜篇：外物至天下 ─────────────────────────────────
    ('q063', 'zz_26_waiwu', '荃者所以在魚，得魚而忘荃', '得意而忘言。', '外物；得魚忘筌'),
    ('q064', 'zz_27_yuyan', '寓言十九，重言十七，巵言日出', '和以天倪。', '寓言；三言'),
    ('q065', 'zz_28_rangwang', '堯以天下讓許由，許由不受。', '許由不受。', '讓王；許由不受'),
    ('q066', 'zz_29_daozhi', '孔子與柳下季爲友', '柳下季之弟名曰盜跖。', '盜跖；孔子與柳下季'),
    ('q067', 'zz_31_yufu', '孔子遊乎緇帷之林', '休坐乎杏壇之上。', '漁父；孔子遊緇帷'),
    ('q068', 'zz_32_lieyukou', '巧者勞，而知者憂', '虛而遨遊者也。', '列禦寇；巧者勞'),
    ('q069', 'zz_33_tianxia', '天下之治方術者，多矣', '曰：无乎不在。', '天下；方術與道術'),
    ('q070', 'zz_33_tianxia', '芴漠无形，變化无常', '未之盡者。', '天下；莊周之學'),
    ('q071', 'zz_33_tianxia', '上與造物者遊', '者爲友。', '天下；莊周之學'),
    ('q072', 'zz_33_tianxia', '不譴是非，以與世俗處。', '以與世俗處。', '天下；不譴是非'),
    # ── 唐疏與後世注家 ───────────────────────────────────
    ('q073', 'chengxuanying_xu', '所言《逍遙遊》者，古今解釋不同', '略為三釋。', '成玄英疏序；逍遙三釋'),
    ('q074', 'chengxuanying_xu', '第二支道林云', '故曰《逍遙遊》。', '成玄英疏序；支遁逍遙義'),
    ('q075', 'nanzhua_zhushu_01', '夫小大雖殊，而放於自得之場', '豈容勝負於其間哉。', '郭象註逍遙遊；適性為逍遙'),
    ('q076', 'nanzhua_zhushu_01', '鵬鲲之實，吾所未詳也', '皆可略之。', '郭象註逍遙遊；寄言以明大意'),
    ('q077', 'nanzhua_zhushu_19', '窮百川之量而縣於河', '此乃生民之所惑也。', '郭象註秋水；小大之惑'),
    ('q078', 'nanzhua_zhushu_35', '為以其有為，則真為也', '又何加焉。', '郭象註天下；方術之為'),
    ('q079', 'wangkaiyun_xu', '注莊子者，隨唐所列，三十有一家', '僅郭象一家。', '王闓運莊子注序；注家存亡'),
    ('q080', 'wangkaiyun_xu', '以莊合老，漢略之誤也', '文士之妄也。', '王闓運莊子注序；莊老莊佛之辨'),
    ('q081', 'zhuangzi_zhangyi_xu', '《漢·藝文志》：《莊子》五十二篇', '不可見矣。', '莊子章義序；五十二篇至三十三篇'),
    ('q082', 'zhuangzi_yi_siku', '按漢蓺文志莊子五十三篇郭象去其巧雜定為三十三篇', '特十之四耳', '莊子翼附錄；郭象刪篇（四庫本無句讀）'),
    ('q083', 'zhuangzi_kouyi_01', '逍遥遊者此篇所立之名也', '即詩與論語所謂樂也', '林希逸口義卷一；逍遙即樂（四庫本無句讀）'),
    ('q084', 'zhuangzi_jiegu', '《莊子》三十三篇，舊有《經典釋文》', '殆無有從事者。', '章炳麟莊子解故序；清儒治莊之少'),
    ('q085', 'chuanshan_tong', '凡莊生之說，皆可因以通君子之道', '而可以成其一說。', '王夫之莊子通敘；以通君子之道'),
    ('q086', 'shiji_063', '莊子者，蒙人也，名周。', '與梁惠王、齊宣王同時。', '史記莊子傳；籍貫時代'),
    ('q087', 'shiji_063', '其學無所不闚，然其要本歸於老子之言。', '大抵率寓言也。', '史記莊子傳；學歸老子、著書寓言'),
    ('q088', 'shiji_063', '作漁父、盜跖、胠篋，以詆訿孔子之徒', '以明老子之術。', '史記莊子傳；詆訿孔子'),
    ('q089', 'hanshu_030', '莊子五十二篇', '莊子五十二篇', '漢書藝文志；僅著錄篇數'),
    ('q090', 'suishu_34', '南華論二十五卷', '南華論音三卷', '隋書經籍志；南華論'),
    ('q091', 'xintangshu_059', '梁曠南華仙人莊子論三十卷', '莊子論三十卷', '新唐書藝文志；南華仙人莊子論'),
    ('q092', 'songshi_205', '張昭《補注莊子》十卷', '《南華真經篇目義》三卷', '宋史藝文志；宋代莊學書目'),
    ('q093', 'tongzhi_067', '莊子指要三十三篇', '三十三篇', '通志藝文略；莊子指要'),
    ('q094', 'xunzi_jiebi', '莊子蔽於天而不知人。', '而不知人。', '荀子解蔽；最早的莊子批評'),
    ('q095', 'shishuo_wenxue', '《莊子·逍遙篇》，舊是難處', '後遂用支理。', '世說新語文學；支遁逍遙新義'),
    ('q096', 'zhuzi_yulei_125', '若曰「旁月日，扶宇宙，揮斥八極，神氣不變」者', '是乃莊生之荒唐', '朱子語類；莊生之荒唐'),
    ('q097', 'ruanji_daren', '大人先生蓋老人也', '不知姓字。', '大人先生傳；理想人格'),
    ('q098', 'tanghuiyao_050', '天寶元年二月二十二日敕文。追贈莊子南華真人。', '所著書為南華真經。', '唐會要卷五十；南華真人與南華真經'),
    ('q099', 'jiutangshu_009', '莊子號為南華真人', '其四子所著書改為真經。', '舊唐書玄宗紀；四真人四真經'),
    ('q100', 'songshi_022', '詔封莊周為微妙元通真君', '配享混元皇帝。', '宋史徽宗紀四；宣和元年封真君'),
    ('q101', 'lisshi_zhenxian_6', '唐玄宗追號為南華真人', '不封微妙元通真君。', '歷世真仙體道通鑑卷六；仙傳莊子（末句錄文有誤）'),
    ('q102', 'zz_01_xiaoyao', '吾將爲名乎？名者，實之賓也', '予无所用天下爲！', '逍遙遊；許由辭天下之實'),
    ('q103', 'zz_02_qiwu', '夫吹萬不同', '怒者其誰邪？', '齊物論；天籟自取'),
    ('q104', 'zz_02_qiwu', '勞神明爲一', '是之謂兩行。', '齊物論；朝三暮四與兩行'),
    ('q105', 'zz_03_yangsheng', '公文軒見右師而驚', '非人也。', '養生主；右師之介'),
    ('q106', 'zz_04_renjianshi', '汝不知夫螳蜋乎', '幾矣！', '人間世；螳臂當車'),
    ('q107', 'zz_05_dechongfu', '有人之形，无人之情', '獨成其天。', '德充符；无情而天'),
    ('q108', 'zz_06_dazongshi', '安排而去化', '乃入於寥天一。', '大宗師；入於寥天一'),
    ('q109', 'zz_07_yingdiwang', '至人之用心若鏡', '故能勝物而不傷。', '應帝王；用心若鏡'),
    ('q110', 'zz_09_mati', '及至伯樂', '馬之死者十二三矣。', '馬蹄；伯樂治馬'),
    ('q111', 'zz_10_quqie', '聖人不死，大盜不止。', '大盜不止。', '胠篋；聖人不死'),
    ('q112', 'zz_11_zaiyou', '廣成子曰：「而所欲問者', '又奚足以語至道？」', '在宥；廣成子論至道'),
    ('q113', 'zz_12_tiandi', '黃帝遊乎赤水之北', '象罔乃可以得之乎！', '天地；象罔得玄珠'),
    ('q114', 'zz_13_tiandao', '桓公讀書於堂上', '古人之糟魄已夫！', '天道；輪扁斲輪'),
    ('q115', 'zz_17_qiushui', '莊子釣於濮水', '吾將曳尾於塗中。', '秋水；寧曳尾於塗中'),
    ('q116', 'zz_18_zhile', '莊子之楚，見空髑髏', '死則无此矣。', '至樂；髑髏之夢'),
    ('q117', 'zz_19_dasheng', '仲尼適楚，出於林中', '其痀僂丈人之謂乎！', '達生；痀僂承蜩'),
    ('q118', 'zz_20_shanmu', '林回棄千金之璧', '此以天屬也。', '山木；林回棄璧'),
    ('q119', 'zz_21_tianzifang', '若夫人者，目擊而道存矣', '亦不可以容聲矣！', '田子方；目擊道存'),
    ('q120', 'zz_24_xuwugui', '莊子送葬，過惠子之墓', '吾无與言之矣。', '徐无鬼；匠石運斤'),
    ('q121', 'zz_25_zeyang', '有國於蝸之左角者曰觸氏', '旬有五日而後反。', '則陽；蝸角觸蠻'),
    ('q122', 'zz_26_waiwu', '周昨來，有中道而呼者', '索我於枯魚之肆！', '外物；涸轍之鮒'),
    ('q123', 'zz_28_rangwang', '原憲居魯', '今憲，貧也，非病也。', '讓王；原憲貧非病'),
    ('q124', 'zz_30_shuojian', '天子之劒，以燕谿、石城爲鋒', '此天子之劒也。', '說劍；天子之劍'),
    ('q125', 'zz_33_tianxia', '惠施多方，其書五車', '其言也不中。', '天下；惠施多方'),
    ('q126', 'huainanzi_yaolue', '考驗乎老莊之術', '以合得失之勢者也。', '淮南子要略；道應考驗老莊'),
    ('q127', 'hanshan_neipian_01', '逍遥者，广大自在之意', '为逍遥之境', '憨山內篇註；以佛解逍遙（代本簡體，照錄）'),
    ('q128', 'chuanshan_jie', '凡句讀段落，通篇大旨', '相對逍遙', '莊子解序；清初讀莊之契合'),
    ('q129', 'songshi_021', '詔太學、辟雍各置', '博士二員。', '宋史徽宗紀三；置莊子博士'),
    ('q130', 'zhuangzi_yi_quewu', '陳碧虛南蕐章句附闕誤一卷', '闕文之意云', '莊子闕誤卷首；校勘體例'),
    ('q131', 'shishuo_wenxue', '初，注《莊子》者數十家', '大暢玄風。', '世說新語文學；向秀解莊'),
    ('q132', 'shishuo_wenxue', '唯《秋水》、《至樂》二篇未竟而秀卒', '遂竊以爲己注。', '世說新語文學；向郭注公案'),
]

VARIANTS = str.maketrans({'無': '无', '為': '爲', '真': '眞', '遊': '游', '間': '閒',
                          '修': '脩', '號': '号', '於': '于', '強': '彊', '嘆': '歎',
                          '群': '羣', '峰': '峯', '啟': '啓', '說': '説'})


def norm(s):
    return s.translate(VARIANTS)


def key(s):
    return re.sub(r'[\s\u3000，。、；：！？「」『』（）〈〉《》·．,.;:!?()\[\]"\'-]', '', s)


def locate(text, needle):
    i = text.find(needle)
    if i >= 0:
        return i, i + len(needle), 'exact'
    nt = norm(text)
    nn = norm(needle)
    k = nt.find(nn)
    if k >= 0:
        return k, k + len(nn), 'variant'
    from difflib import SequenceMatcher
    sm = SequenceMatcher(None, text, needle, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size]
    if not blocks:
        return -1, -1, 'fail'
    covered = sum(b.size for b in blocks)
    if covered / len(needle) < 0.7:
        return -1, -1, 'fail'
    i = blocks[0].a
    je = blocks[-1].a + blocks[-1].size
    if je - i > 2.2 * len(needle):
        return -1, -1, 'fail'
    return i, je, 'fuzzy'


def find_in(text, needle, offset=0, limit=None):
    """Locate needle in text[offset:limit]; return absolute (i, end, mode)."""
    seg = text[offset:limit]
    i, ie, mode = locate(seg, needle)
    if i < 0:
        return -1, -1, mode
    return offset + i, offset + ie, mode


def extend_to_boundary(text, pos):
    """Extend a quote end to the next sentence-final punctuation."""
    if pos > 0 and text[pos - 1] in '。！？；」』':
        return pos
    n = len(text)
    k = pos
    while k < n and text[k] in '」』”’）':
        k += 1
    if k < n and text[k] in '。！？；':
        return k + 1
    for k in range(pos, min(n, pos + 16)):
        if text[k] in '。！？':
            return k + 1
    return pos


def build(check=False):
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    out, problems = [], []
    for qid, k, start, end, note in SPECS:
        path = os.path.join(SRC, k + '.txt')
        if not os.path.isfile(path):
            problems.append('%s SOURCE MISSING %s' % (qid, k))
            continue
        text = open(path, encoding='utf-8').read()
        i, ie, fz1 = locate(text, start)
        if i < 0:
            problems.append('%s START NOT FOUND in %s: %r' % (qid, k, start))
            continue
        j, je, fz2 = find_in(text, end, i)
        if j < 0:
            problems.append('%s END NOT FOUND/AFTER in %s: %r' % (qid, k, end))
            continue
        je = extend_to_boundary(text, je)
        quote = text[i:je].strip()
        for bad in ('{{', '}}', '<', '>', 'FILE', 'frameless', '〔'):
            if bad in quote:
                problems.append('%s RESIDUE %r in quote' % (qid, bad))
        if len(quote) > 300:
            problems.append('%s LONG %d chars' % (qid, len(quote)))
        if 'fuzzy' in (fz1, fz2):
            problems.append('%s FUZZY %s' % (qid, ' '.join(
                x for x, f in (('start', fz1), ('end', fz2)) if f == 'fuzzy')))
        entry = manifest.get(k) or manifest[re.sub(r'_(jing|zhu)$', '', k)]
        out.append({
            'id': qid, 'key': k, 'note': note, 'quote': quote,
            'chars': len(quote),
            'sha256': hashlib.sha256(quote.encode('utf-8')).hexdigest(),
            'snapshot_revid': entry.get('revid'),
            'evidence_tier': entry.get('evidence_tier'),
        })
        if check:
            print('%s %-20s %4d %s ... %s' % (qid, k, len(quote),
                                             quote[:30].replace('\n', ' '),
                                             quote[-18:].replace('\n', ' ')))
    out.sort(key=lambda x: x['id'])
    if not check:
        with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8') as f:
            yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)
        print('wrote %d quotes' % len(out))
    for p in problems:
        print('PROBLEM', p)
    print('problems:', len(problems))


if __name__ == '__main__':
    build(check='--check' in sys.argv)
