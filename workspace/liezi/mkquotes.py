# -*- coding: utf-8 -*-
"""Build quotes.yaml for the Liezi article by slicing exact spans.

Each spec is (id, key, start-marker, end-marker, note).  Chapter quotations are
taken from the punctuated 白文 transcription (lz_01..lz_08) and then checked
against the punctuation-free Siku 經文 (skqsj_01..skqsj_08); a quotation that
matches the Siku text after punctuation is graded B, otherwise C.  Front
matter, 史志 and criticism are sliced from their own snapshots.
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
    # ── 導論 ─────────────────────────────────────────────
    ('q001', 'lz_01_tianrui', '子列子居鄭圃', '猶衆庶也', '天瑞；開篇記列子居鄭圃'),
    ('q002', 'siku_front', '列子者鄭人也', '號曰道家', '劉向目錄；里籍與學派'),
    ('q003', 'bian_liezi', '不知向言魯穆公時', '何乖錯至如是', '柳宗元；穆公年代之疑'),
    ('q004', 'siku_front', '其書大略明羣有以至虚為宗', '萬品以終滅為驗', '張湛序；一書宗旨'),
    ('q005', 'siku_front', '書凡八篇', '與漢志所載相合', '四庫提要；篇數'),

    # ── 名相 ─────────────────────────────────────────────
    ('q006', 'lz_01_tianrui', '或謂子列子曰', '虛者無貴也', '天瑞；貴虛'),
    ('q007', 'lz_01_tianrui', '有生不生', '不化者能化化', '天瑞；生化'),
    ('q008', 'lz_06_liming', '不知所以然而然', '命也', '力命；命'),
    ('q009', 'lz_06_liming', '力謂命曰', '奚若我哉', '力命；力與命'),
    ('q010', 'lz_03_zhoumuwang', '覺有八徵', '夢有六候', '周穆王；夢'),
    ('q011', 'lz_08_shuofu', '形枉則影曲', '而不在影', '說符；符應'),

    # ── 史料地圖 ─────────────────────────────────────────
    ('q012', 'hanshu_030', '文子九篇', '列子八篇', '漢書藝文志；著錄'),
    ('q013', 'suishu_034', '《列子》八卷', '張湛注', '隋書經籍志；著錄'),
    ('q014', 'xintangshu_059', '張湛注列子八卷', '張湛注列子八卷', '新唐書藝文志；著錄'),
    ('q015', 'siku_front', '趙希弁讀書附志', '今所行本皆無此卷', '四庫提要；高麗十卷本'),

    # ── 其人 ─────────────────────────────────────────────
    ('q016', 'lz_01_tianrui', '國不足', '壺子何言哉', '天瑞；將嫁於衛'),
    ('q017', 'siku_front', '列子者鄭人也', '與鄭繆公同時', '劉向目錄；年代'),
    ('q018', 'bian_liezi', '《史記》：鄭繻公二十四年', '子陽正與列子同時', '柳宗元；以子陽定年'),
    ('q019', 'lz_08_shuofu', '子列子窮', '此吾所以不受也', '說符；子陽遺粟'),
    ('q020', 'lz_02_huangdi', '列子師老商氏', '乘風而歸', '黃帝；御風'),
    ('q021', 'lz_04_zhongni', '子列子既師壺丘子林', '不相謁請', '仲尼；與南郭子'),

    # ── 其書 ─────────────────────────────────────────────
    ('q022', 'siku_front', '所校中書列子五篇', '定著八篇', '劉向目錄；校定八篇'),
    ('q023', 'siku_front', '章亂布在諸篇中', '如此者衆', '劉向目錄；章亂字誤'),
    ('q024', 'siku_front', '先君所録書中', '參校有無始得全備', '張湛序；聚書得全'),
    ('q025', 'zhizhai_09', '《列子》八卷', '穆公時人', '直齋書錄解題；著錄'),
    ('q026', 'xintangshu_059', '列子為沖虛真經', '文子為通玄真經', '新唐書注；天寶改題'),
    ('q027', 'siku_front', '其注自張湛以外', '散附各句下', '四庫提要；注釋源流'),

    # ── 天瑞 ─────────────────────────────────────────────
    ('q028', 'lz_01_tianrui', '不生者能生生', '不化者能化化', '天瑞；生化之主'),
    ('q029', 'lz_01_tianrui', '有太易', '太素者質之始也', '天瑞；太易四始'),
    ('q030', 'lz_01_tianrui', '易變而為一', '清輕者上為天', '天瑞；生成鏈'),
    ('q031', 'lz_01_tianrui', '杞國有人憂天地崩墜', '奈何憂其壞', '天瑞；杞人憂天'),
    ('q032', 'lz_01_tianrui', '長廬子聞而笑之', '奚為不憂哉', '天瑞；長廬子'),
    ('q033', 'lz_01_tianrui', '子列子聞而笑曰', '吾何容心哉', '天瑞；壞與不壞'),
    ('q034', 'lz_01_tianrui', '齊之國氏大富', '請其術', '天瑞；國氏向氏'),
    ('q035', 'lz_01_tianrui', '東郭先生曰', '皆惑也', '天瑞；盜之公私'),

    # ── 黃帝 ─────────────────────────────────────────────
    ('q036', 'lz_02_huangdi', '黃帝即位十有五年', '遊於華胥氏之國', '黃帝；華胥之夢'),
    ('q037', 'lz_02_huangdi', '其國無師長', '都無所畏忌', '黃帝；華胥之國'),
    ('q038', 'lz_02_huangdi', '列姑射山', '不食五穀', '黃帝；姑射神人'),
    ('q039', 'lz_02_huangdi', '自吾之事夫子友若人也', '心凝形釋骨肉都融', '黃帝；九年之學'),
    ('q040', 'lz_02_huangdi', '竟不知風乘我邪', '我乘風乎', '黃帝；御風之問'),
    ('q041', 'lz_02_huangdi', '至人潛行不空', '非智巧果敢之列', '黃帝；至人'),
    ('q042', 'lz_02_huangdi', '夫醉者之墜於車也', '故物莫之能傷也', '黃帝；醉者神全'),
    ('q043', 'lz_02_huangdi', '商丘開曰', '心一而已', '黃帝；商丘開之誠'),
    ('q044', 'lz_02_huangdi', '紀渻子為周宣王養鬭雞', '其德全矣', '黃帝；木雞'),
    ('q045', 'lz_02_huangdi', '宋有狙公者', '朝四而暮三', '黃帝；朝三暮四'),

    # ── 周穆王 ───────────────────────────────────────────
    ('q046', 'lz_03_zhoumuwang', '周穆王時', '化人來', '周穆王；化人'),
    ('q047', 'lz_03_zhoumuwang', '化人曰', '形奚動哉', '周穆王；神遊'),
    ('q048', 'lz_03_zhoumuwang', '奚謂八徵', '神所交也', '周穆王；八徵六候'),
    ('q049', 'lz_03_zhoumuwang', '神遇爲夢', '神形所遇', '周穆王；神遇為夢'),
    ('q050', 'lz_03_zhoumuwang', '周之尹氏大治產', '其樂無比', '周穆王；役夫之夢'),
    ('q051', 'lz_03_zhoumuwang', '鄭人有薪於野者', '遂以爲夢焉', '周穆王；鹿夢'),
    ('q052', 'lz_03_zhoumuwang', '宋陽里華子中年病忘', '一朝都除', '周穆王；華子病忘'),
    ('q053', 'lz_03_zhoumuwang', '秦人逢氏有子', '無不倒錯者焉', '周穆王；迷罔'),
    ('q054', 'lz_03_zhoumuwang', '燕人生於燕', '悲心更微', '周穆王；燕人還國'),

    # ── 仲尼 ─────────────────────────────────────────────
    ('q055', 'lz_04_zhongni', '仲尼閒居', '樂天知命故不憂', '仲尼；樂天知命'),
    ('q056', 'lz_04_zhongni', '老聃之弟子有亢倉子者', '以耳視而目聽', '仲尼；亢倉子'),
    ('q057', 'lz_04_zhongni', '西方之人有聖者焉', '民無能名焉', '仲尼；西方聖人'),
    ('q058', 'lz_04_zhongni', '得意者無言', '無知為知亦知', '仲尼；得意無言'),
    ('q059', 'lz_04_zhongni', '龍叔謂文摯曰', '方寸之地虛矣', '仲尼；龍叔之疾'),
    ('q060', 'lz_04_zhongni', '關尹喜曰', '其應若響', '仲尼；關尹之道'),

    # ── 湯問 ─────────────────────────────────────────────
    ('q061', 'lz_05_tangwen', '殷湯問於夏革曰', '古初無物', '湯問；古初有物'),
    ('q062', 'lz_05_tangwen', '無極之外復無無極', '無盡復無無盡', '湯問；無極'),
    ('q063', 'lz_05_tangwen', '然則天地亦物也', '故百川水潦歸焉', '湯問；女媧共工'),
    ('q064', 'lz_05_tangwen', '渤海之東', '名曰歸墟', '湯問；歸墟'),
    ('q065', 'lz_05_tangwen', '太行王屋二山', '河陽之北', '湯問；愚公之山'),
    ('q066', 'lz_05_tangwen', '北山愚公長息曰', '何苦而不平', '湯問；愚公之志'),
    ('q067', 'lz_05_tangwen', '夸父不量力', '生鄧林', '湯問；夸父'),
    ('q068', 'lz_05_tangwen', '周穆王西巡狩', '臣之所造能倡者', '湯問；偃師'),
    ('q069', 'lz_05_tangwen', '伯牙善鼓琴', '鍾子期必得之', '湯問；知音'),
    ('q070', 'lz_05_tangwen', '紀昌者', '而後可言射矣', '湯問；紀昌學射'),

    # ── 力命 ─────────────────────────────────────────────
    ('q071', 'lz_06_liming', '力謂命曰', '我力之所能也', '力命；力之所爭'),
    ('q072', 'lz_06_liming', '既謂之命', '朕豈能識之哉', '力命；命之自運'),
    ('q073', 'lz_06_liming', '東郭先生曰', '皆天也非人也', '力命；厚德薄命'),
    ('q074', 'lz_06_liming', '管仲嘗歎曰', '知我者鮑叔也', '力命；管鮑'),
    ('q075', 'lz_06_liming', '可以生而生', '皆命也', '力命；天福天罰'),
    ('q076', 'lz_06_liming', '齊景公游於牛山', '臣之所爲獨竊笑也', '力命；牛山之泣'),
    ('q077', 'lz_06_liming', '魏人有東門吳者', '臣奚憂焉', '力命；東門吳'),
    ('q078', 'lz_06_liming', '農赴時', '命使然也', '力命；四民'),

    # ── 楊朱 ─────────────────────────────────────────────
    ('q079', 'lz_07_yangzhu', '楊朱游於魯', '奚以名爲', '楊朱；名'),
    ('q080', 'lz_07_yangzhu', '名者', '僞而已矣', '楊朱；名偽'),
    ('q081', 'lz_07_yangzhu', '百年壽之大齊', '奚樂哉', '楊朱；百年'),
    ('q082', 'lz_07_yangzhu', '萬物所異者生也', '奚遑死後', '楊朱；齊生死'),
    ('q083', 'lz_07_yangzhu', '子產相鄭', '公孫穆', '楊朱；子產兄弟'),
    ('q084', 'lz_07_yangzhu', '朝穆曰', '弗若死矣', '楊朱；朝穆之辯'),
    ('q085', 'lz_07_yangzhu', '衛端木叔者', '不爲子孫留財', '楊朱；端木叔'),
    ('q086', 'lz_07_yangzhu', '古之人損一毫利天下不與也', '天下治矣', '楊朱；為我'),
    ('q087', 'lz_07_yangzhu', '生民之不得休息', '制命在外', '楊朱；四事'),

    # ── 說符 ─────────────────────────────────────────────
    ('q088', 'lz_08_shuofu', '子列子學於壺丘子林', '持後而處先', '說符；持後'),
    ('q089', 'lz_08_shuofu', '列子學射', '察其所以然', '說符；學射'),
    ('q090', 'lz_08_shuofu', '宋人有爲其君以玉爲楮葉者', '不恃智巧', '說符；玉楮葉'),
    ('q091', 'lz_08_shuofu', '秦穆公謂伯樂曰', '天下之馬也', '說符；九方皋'),
    ('q092', 'lz_08_shuofu', '楊子之鄰人亡羊', '所以反也', '說符；歧路亡羊'),
    ('q093', 'lz_08_shuofu', '人有亡鈇者', '無似竊鈇者', '說符；亡鈇'),
    ('q094', 'lz_08_shuofu', '昔齊人有欲金者', '徒見金', '說符；攫金'),
    ('q095', 'lz_08_shuofu', '牛缺者', '乃相與追而殺之', '說符；牛缺'),
    ('q096', 'lz_08_shuofu', '鮑氏之子年十二', '虎狼生肉者哉', '說符；萬物並生'),

    # ── 貴虛與魏晉玄學 ───────────────────────────────────
    ('q097', 'siku_front', '其書大略明羣有以至虚為宗', '水火可蹈', '張湛序；至虛之宗'),
    ('q098', 'lz_01_tianrui', '非其名也', '失其所矣', '天瑞；靜虛'),
    ('q099', 'shizi_01', '墨子貴兼', '列子貴虛', '尸子廣澤；列子貴虛'),
    ('q100', 'siku_front', '爾雅疏引尸子廣澤篇', '實有列子', '四庫提要；列子非寓名'),
    ('q101', 'zhuzi_125', '列子平淡疏曠', '列子平淡疏曠', '朱子語類；列子氣象'),
    ('q102', 'siku_front', '屬辭引𩔖', '多稱其言', '張湛序；與莊子相似'),

    # ── 佛教與列子 ───────────────────────────────────────
    ('q103', 'siku_front', '然所明往往與佛經相參', '大歸同於老莊', '張湛序；與佛經相參'),
    ('q104', 'zhuzi_125', '列子語', '佛氏多用之', '朱子語類；佛氏用列子'),
    ('q105', 'zuilu_liezi', '列子知內觀矣', '手有捫而足有藉也', '龔自珍；列子知內觀'),
    ('q106', 'siku_front', '葉夢得避暑録話', '反多迷失', '四庫提要；葉夢得之議'),
    ('q107', 'lz_04_zhongni', '我體合於心', '其自知而已矣', '仲尼；亢倉子之自知'),

    # ── 辨偽史 ───────────────────────────────────────────
    ('q108', 'bian_liezi', '劉向古稱博極群書', '不知向何以言之如此', '柳宗元；辨列子'),
    ('q109', 'bian_liezi', '其後張湛徒知怪', '非其實', '柳宗元；張湛之失'),
    ('q110', 'bian_liezi', '其楊朱力命疑其楊子書', '不可信', '柳宗元；楊朱力命之疑'),
    ('q111', 'siku_front', '其後髙似孫緯畧', '並無其人', '四庫引高似孫；疑無其人'),
    ('q112', 'siku_front', '今考第五卷湯問篇中', '更無疑義', '四庫；辭非禦寇手'),
    ('q113', 'siku_front', '子列子則决為傳其學者所追記', '非禦冦自著', '四庫；追記師言'),
    ('q114', 'junzhai_11', '劉向以二義乖背', '不似一家之言', '郡齋；力命楊朱二義'),
    ('q115', 'zhuzi_125', '列子在前', '少事實', '朱子語類；列子迂僻'),
    ('q116', 'junzhai_11', '予以為非也', '非不同也', '郡齋；二篇未嘗不同'),

    # ── 道教化 ───────────────────────────────────────────
    ('q117', 'tanghuiyao_050', '天寶元年二月二十二日敕文', '列子號沖虛真人', '唐會要；天寶封號'),
    ('q118', 'tianbao_zou', '列子號沖虛真人', '並望隨號稱經', '天寶奏；隨號稱經'),
    ('q119', 'xintangshu_059', '天寶元年', '列子為沖虛真經', '新唐書注；封號改題'),
    ('q120', 'songshi_007', '戊子，葺周六廟', '加號列子', '宋史真宗紀；景德加號'),
    ('q121', 'junzhai_11', '唐號沖虛真經', '至德之號', '郡齋；唐宋加號'),
    ('q122', 'siku_front', '唐桞宗元集有辨列子一篇', '遂誤為鄭耶', '四庫提要；述柳說'),

    # ── 版本與注家 ───────────────────────────────────────
    ('q123', 'zhizhai_09', '《列子注》八卷', '張湛處度撰', '直齋；張湛注'),
    ('q124', 'zhizhai_09', '《列子釋文》二卷', '殷敬順撰', '直齋；殷敬順釋文'),
    ('q125', 'songshi_205', '張湛列子音義一卷', '張湛列子音義一卷', '宋史藝文志；音義'),
    ('q126', 'siku_front', '明人刋本往往如是', '不足訝也', '四庫提要；明刊淆亂'),
    ('q127', 'siku_front', '此本亦散附各句下', '不辨孰張孰𣪞', '四庫提要；注釋混雜'),

    # ── 現代研究與漢語史 ─────────────────────────────────
    ('q128', 'zhuzi_125', '列子固好', '不如莊子', '朱子語類；列子困弱'),
    ('q129', 'zhuzi_125', '列子比莊子又較細膩', '列子比莊子又較細膩', '朱子語類；列子細膩'),
    ('q130', 'bian_liezi', '其文辭類莊子而尤質厚', '好文者可廢耶', '柳宗元；文辭質厚'),
    ('q131', 'zuilu_liezi', '莊子見道十三四', '列子見道十七八', '龔自珍；莊列高下'),

    # ── 列子與莊子 ───────────────────────────────────────
    ('q132', 'zz_01_xiaoyao', '夫列子御風而行', '泠然善也', '莊子逍遙遊；御風'),
    ('q133', 'zz_07_yingdiwang', '列子見之而心醉', '歸以告壺子', '莊子應帝王；壺子'),
    ('q134', 'zz_28_rangwang', '子列子窮', '君無乃爲不好士乎', '莊子讓王；列子窮'),
    ('q135', 'bian_liezi', '莊周為放依其辭', '皆出列子', '柳宗元；莊依列辭'),
    ('q136', 'zhuzi_125', '莊子全寫列子', '又變得峻奇', '朱子語類；莊寫列子'),

    # ── 結論 ─────────────────────────────────────────────
    ('q137', 'bian_liezi', '其虛泊寥闊', '其近是歟', '柳宗元；虛泊寥闊'),
    ('q138', 'lz_01_tianrui', '生者不能不生', '故常生常化', '天瑞；生化之不得已'),
]

VARIANTS = str.maketrans({
    '爲': '為', '於': '于', '强': '強', '眞': '真', '虛': '虚',
    '說': '説', '眾': '衆', '內': '内', '戶': '户', '教': '敎',
    '并': '竝', '僞': '偽', '徃': '往', '决': '決', '髙': '高',
    '録': '錄', '邨': '村', '却': '卻', '旣': '既', '卽': '即',
    '隂': '陰', '陽': '陽', '羣': '群', '綫': '線', '舎': '舍',
    '㓂': '寇', '冦': '寇', '槩': '概', '寳': '寶', '寕': '寧',
    '𣪞': '殷', '脩': '修', '敍': '敘', '敘': '敘', '譌': '訛', '无': '無',
    # 異體／俗字（純字形，不改文義）
    '宫': '宮', '乗': '乘', '産': '產', '絶': '絕', '逺': '遠', '徳': '德',
    '歩': '步', '顔': '顏', '横': '橫', '㡬': '幾', '耼': '聃', '渇': '渴',
    '鼔': '鼓', '逹': '達', '𩔖': '類', '静': '靜', '盖': '蓋', '岀': '出',
    '𥬇': '笑', '娯': '娛', '讃': '讚', '厨': '廚', '㕑': '廚', '踈': '疏',
    '榖': '穀', '潜': '潛', '𤍠': '熱', '胷': '胸', '㳺': '遊', '𠉀': '候',
    '𧼈': '趣', '逄': '逢', '恵': '惠', '黒': '黑', '甞': '嘗', '㣲': '微',
    '毁': '毀', '𨽻': '隸', '夲': '本', '兾': '冀', '廵': '巡', '柰': '奈',
    '啇': '商', '夀': '壽', '昬': '昏', '賔': '賓', '别': '別', '没': '沒',
    '𥙷': '補', '摰': '摯', '鬪': '鬭', '𥈤': '睫', '𠾱': '噆',
})


def norm(s):
    return s.translate(VARIANTS)


def key(s):
    return re.sub(r'[\s\u3000，。、；：！？「」『』（）〈〉《》·．,.;:!?()\[\]"\'-]', '', s)


PUNCT = set('，。、；：！？「」『』（）〈〉《》·．,.;:!?()[]"\'-—…　 ')


def cleaned(s):
    """Return (normalised string without punctuation, index map to original)."""
    chars, idx = [], []
    for i, ch in enumerate(s):
        c = VARIANTS.get(ch, ch)
        if c in PUNCT or ch.isspace():
            continue
        chars.append(c)
        idx.append(i)
    return ''.join(chars), idx


def locate(text, needle):
    i = text.find(needle)
    if i >= 0:
        return i, i + len(needle), 'exact'
    nt = norm(text)
    nn = norm(needle)
    k = nt.find(nn)
    if k >= 0:
        return k, k + len(nn), 'variant'
    ct, idx = cleaned(text)
    cn, _ = cleaned(needle)
    if cn:
        k = ct.find(cn)
        if k >= 0:
            return idx[k], idx[k + len(cn) - 1] + 1, 'punct'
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
    seg = text[offset:limit]
    i, ie, mode = locate(seg, needle)
    if i < 0:
        return -1, -1, mode
    return offset + i, offset + ie, mode


def extend_to_boundary(text, pos):
    if pos > 0 and text[pos - 1] in '。！？；」』':
        return pos
    n = len(text)
    k = pos
    while k < n and text[k] in '」』”’）':
        k += 1
    if k < n and text[k] in '。！？；':
        return k + 1
    for k in range(pos, min(n, pos + 20)):
        if text[k] in '。！？':
            return k + 1
    return pos


CHAPTER = {n: 'skqsj_%02d' % i for i, n in enumerate(
    ['lz_01_tianrui', 'lz_02_huangdi', 'lz_03_zhoumuwang', 'lz_04_zhongni',
     'lz_05_tangwen', 'lz_06_liming', 'lz_07_yangzhu', 'lz_08_shuofu'], 1)}


def in_siku(quote, chapter_key):
    path = os.path.join(SRC, chapter_key + '.txt')
    text = key(norm(open(path, encoding='utf-8').read()))
    return key(norm(quote)) in text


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
        quote = re.sub(r'(?<!\n)\n(?!\n)', '', text[i:je]).strip()
        quote = re.sub(r'\s*=+\s*', '', quote).strip()
        for bad in ('{{', '}}', '<', '>', 'FILE', 'frameless', '〔', '[[', ']]', '□'):
            if bad in quote:
                problems.append('%s RESIDUE %r in quote' % (qid, bad))
        if len(quote) > 340:
            problems.append('%s LONG %d chars' % (qid, len(quote)))
        if 'fuzzy' in (fz1, fz2):
            problems.append('%s FUZZY %s' % (qid, ' '.join(
                x for x, f in (('start', fz1), ('end', fz2)) if f == 'fuzzy')))
        entry = manifest.get(k)
        tier = entry.get('evidence_tier') if entry else None
        if k in CHAPTER:
            tier = 'B' if in_siku(quote, CHAPTER[k]) else 'C'
        out.append({
            'id': qid, 'key': k, 'note': note, 'quote': quote,
            'chars': len(quote),
            'sha256': hashlib.sha256(quote.encode('utf-8')).hexdigest(),
            'snapshot_revid': entry.get('revid') if entry else None,
            'evidence_tier': tier,
        })
        if check:
            print('%s %-18s %-2s %4d %s ... %s' % (
                qid, k, tier, len(quote),
                quote[:24].replace('\n', ' '), quote[-12:].replace('\n', ' ')))
    out.sort(key=lambda x: x['id'])
    if not check:
        with open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8',
                  newline='\n') as f:
            yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)
        print('wrote %d quotes' % len(out))
    for p in problems:
        print('PROBLEM', p)
    print('problems:', len(problems))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(build(check='--check' in sys.argv))
