# -*- coding: utf-8 -*-
"""Build quotes.yaml by *slicing* exact spans out of the local snapshots.

Each entry is (id, key, start-marker, end-marker, note).  The quote text is
copied character-for-character from the snapshot between the first occurrence
of start-marker and the next occurrence of end-marker (inclusive), so the
registry can never drift into retyped-from-memory text.
"""
import json
import os
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

SPECS = [
    # ── 《孟子》白文：梁惠王 ─────────────────────────────
    ('q001', 'mengzi_lianghuiwang_shang', '孟子見梁惠王。王曰：「叟', '何必曰利？」', '梁惠王上1；開篇義利之辨'),
    ('q002', 'mengzi_lianghuiwang_shang', '梁惠王曰：「寡人之於國也', '斯天下之民至焉。', '梁惠王上3；五十步笑百步'),
    ('q003', 'mengzi_lianghuiwang_shang', '如有不嗜殺人者', '沛然誰能御之', '梁惠王上6；不嗜殺人者能一之'),
    ('q004', 'mengzi_lianghuiwang_shang', '無恆產而有恆心者', '罔民而可為也？', '梁惠王上7；恆產與恆心'),
    ('q005', 'mengzi_lianghuiwang_shang', '五畝之宅，樹之以桑，五十者可以衣帛矣；雞豚狗彘之畜，無失其時，七十者可以食肉矣；百畝之田，勿奪其時，八口之家', '黎民不饑不寒', '梁惠王上7；五畝之宅與衣帛食肉'),
    ('q006', 'mengzi_lianghuiwang_shang', '八口之家可以無饑矣；謹庠序之教', '頒白者不負戴於道路矣', '梁惠王上7；庠序之教與孝悌'),
    ('q007', 'mengzi_lianghuiwang_shang', '老吾老', '天下可運於掌', '梁惠王上7；推恩'),
    ('q008', 'mengzi_lianghuiwang_xia', '曰：「獨樂樂', '則王矣。', '梁惠王下1；與民同樂'),
    ('q009', 'mengzi_lianghuiwang_xia', '樂以天下', '憂以天下', '梁惠王下4；樂憂以天下'),
    ('q010', 'mengzi_lianghuiwang_xia', '齊宣王問曰：「湯放桀', '未聞弒君也。」', '梁惠王下8；誅一夫'),
    # ── 公孫丑 ────────────────────────────────────────
    ('q011', 'mengzi_gongsunchou_shang', '我四十不動心', '我四十不動心', '公孫丑上2；不動心'),
    ('q012', 'mengzi_gongsunchou_shang', '敢問何謂浩然之氣', '而又害之。', '公孫丑上2；浩然之氣與揠苗'),
    ('q013', 'mengzi_gongsunchou_shang', '詖辭知其所蔽', '必從吾言矣。」', '公孫丑上2；知言'),
    ('q014', 'mengzi_gongsunchou_shang', '人皆有不忍人之心。先王', '非人也。', '公孫丑上6；不忍人之心'),
    ('q015', 'mengzi_gongsunchou_shang', '惻隱之心，仁之端也', '不足以事父母。', '公孫丑上6；四端'),
    ('q016', 'mengzi_gongsunchou_shang', '以力假仁者霸', '以德行仁者王', '公孫丑上3；王霸之別'),
    ('q017', 'mengzi_gongsunchou_shang', '子路，人告之以有過則喜', '與人為善', '公孫丑上8；與人為善'),
    ('q018', 'mengzi_gongsunchou_shang', '禍福無不自己求之者', '禍福無不自己求之者', '公孫丑上4；禍福自求'),
    ('q019', 'mengzi_gongsunchou_xia', '天時不如地利，地利不如人和。三里', '戰必勝矣', '公孫丑下1；天時地利人和'),
    ('q020', 'mengzi_gongsunchou_xia', '得道者多助', '失道者寡助', '公孫丑下1；得道多助'),
    ('q021', 'mengzi_gongsunchou_xia', '域民不以封疆之界', '戰必勝矣。', '公孫丑下1；域民與得道'),
    ('q022', 'mengzi_gongsunchou_xia', '五百年必有王者興', '舍我其誰也', '公孫丑下13；五百年與舍我其誰'),
    # ── 滕文公 ────────────────────────────────────────
    ('q023', 'mengzi_tengwengong_shang', '孟子道性善', '言必稱堯、舜', '滕文公上1；性善與稱堯舜'),
    ('q024', 'mengzi_tengwengong_shang', '有恒產者有恒心', '取於民有制', '滕文公上3；恆產恆心與取民有制'),
    ('q025', 'mengzi_tengwengong_shang', '勞心者治人', '天下之通義也', '滕文公上4；勞心勞力'),
    ('q026', 'mengzi_tengwengong_shang', '設為庠序學校以教之', '小民親於下', '滕文公上3；庠序學校'),
    ('q027', 'mengzi_tengwengong_xia', '富貴不能淫', '此之謂大丈夫', '滕文公下2；大丈夫'),
    ('q028', 'mengzi_tengwengong_xia', '楊朱、墨翟之言盈天下', '孔子之道不著', '滕文公下9；楊墨與孔子之道'),
    ('q029', 'mengzi_tengwengong_xia', '孔子懼，作《春秋》', '罪我者，其惟《春秋》乎', '滕文公下9；作春秋'),
    ('q030', 'mengzi_tengwengong_xia', '枉己者', '未有能直人者也', '滕文公下1；枉己不能直人'),
    # ── 離婁 ──────────────────────────────────────────
    ('q031', 'mengzi_lilou_shang', '不以規矩', '不能成方員', '離婁上1；規矩方圓'),
    ('q032', 'mengzi_lilou_shang', '三代之得天下也以仁', '失天下也以不仁', '離婁上3；仁與不仁'),
    ('q033', 'mengzi_lilou_shang', '得其民斯得天下矣', '得其心有道', '離婁上9；得民與得心'),
    ('q034', 'mengzi_lilou_shang', '道在邇，而求諸遠', '事在易，而求諸難', '離婁上11；道在邇'),
    ('q035', 'mengzi_lilou_shang', '存乎人者，莫良於眸子', '胸中正，則眸子瞭焉', '離婁上15；眸子'),
    ('q036', 'mengzi_lilou_shang', '愛人不親，反其仁', '禮人不答，反其敬', '離婁上4；反求諸己'),
    ('q037', 'mengzi_lilou_xia', '王者之跡熄而《詩》亡', '然後《春秋》作', '離婁下21；詩亡春秋作'),
    ('q038', 'mengzi_lilou_xia', '人之所以異於禽獸者幾希', '君子存之', '離婁下19；幾希'),
    ('q039', 'mengzi_lilou_xia', '君子所以異於人者，以其存心也', '以禮存心', '離婁下28；存心'),
    ('q040', 'mengzi_lilou_xia', '大人者，言不必信', '惟義所在', '離婁下11；言不必信'),
    # ── 萬章 ──────────────────────────────────────────
    ('q041', 'mengzi_wanchang_shang', '天子不能以天下與人', '天子不能以天下與人', '萬章上5；天子不能以天下與人'),
    ('q042', 'mengzi_wanchang_xia', '伯夷目不視惡色', '懦夫有立志', '萬章下1；伯夷之清'),
    ('q043', 'mengzi_wanchang_xia', '齊宣王問卿', '易位', '萬章下9；貴戚之卿可易位'),
    ('q044', 'mengzi_wanchang_xia', '頌其詩，讀其書', '是以論其世也', '萬章下8；知人論世'),
    # ── 告子 ──────────────────────────────────────────
    ('q045', 'mengzi_gaozi_shang', '告子曰：「性，猶杞柳也', '猶以杞柳為桮棬', '告子上1；杞柳之喻'),
    ('q046', 'mengzi_gaozi_shang', '告子曰：「性，猶湍水也', '猶水之無分於東西也', '告子上2；湍水之喻'),
    ('q047', 'mengzi_gaozi_shang', '告子曰：「食、色，性也', '非外也', '告子上4；告子仁內義外'),
    ('q048', 'mengzi_gaozi_shang', '孟子曰：「乃若其情則可以為善矣', '我固有之也', '告子上6；乃若其情'),
    ('q049', 'mengzi_gaozi_shang', '牛山之木嘗美矣', '非無萌蘗之生焉', '告子上8；牛山之木'),
    ('q050', 'mengzi_gaozi_shang', '魚，我所欲也', '舍生而取義者也', '告子上10；捨生取義'),
    ('q051', 'mengzi_gaozi_shang', '仁，人心也。義，人路也', '仁，人心也。義，人路也', '告子上11；仁義人心人路'),
    ('q052', 'mengzi_gaozi_shang', '學問之道無他', '求其放心而已矣', '告子上11；求放心'),
    ('q053', 'mengzi_gaozi_shang', '有天爵者，有人爵者', '此天爵也', '告子上16；天爵人爵'),
    ('q054', 'mengzi_gaozi_xia', '人皆可以為堯舜', '人皆可以為堯舜', '告子下2；人皆可為堯舜'),
    ('q055', 'mengzi_gaozi_xia', '生於憂患', '死於安樂', '告子下15；生於憂患'),
    # ── 盡心 ──────────────────────────────────────────
    ('q056', 'mengzi_jinxin_shang', '盡其心者，知其性也', '則知天矣', '盡心上1；盡心知性知天'),
    ('q057', 'mengzi_jinxin_shang', '求則得之', '舍則失之', '盡心上3；求則得之'),
    ('q058', 'mengzi_jinxin_shang', '萬物皆備於我矣', '強恕而行', '盡心上4；萬物皆備'),
    ('q059', 'mengzi_jinxin_shang', '人之所不學而能者，其良能也', '良知', '盡心上15；良知良能'),
    ('q060', 'mengzi_jinxin_xia', '民為貴', '君為輕', '盡心下14；民貴君輕'),
    ('q061', 'mengzi_jinxin_shang', '孔子登東山而小魯', '觀於海者難為水', '盡心上24；登東山'),
    ('q062', 'mengzi_jinxin_shang', '窮則獨善其身', '達則兼善天下', '盡心上9；獨善兼善'),
    ('q063', 'mengzi_jinxin_shang', '孟子曰：「君子有三樂，而王天下不與存焉', '得天下英才而教育之，三樂也', '盡心上20；君子三樂'),
    ('q064', 'mengzi_jinxin_xia', '《春秋》無義戰', '敵國不相征也', '盡心下2；春秋無義戰'),
    ('q065', 'mengzi_jinxin_xia', '盡信《書》，則不如無《書》', '何其血之流杵也', '盡心下3；盡信書'),
    ('q066', 'mengzi_jinxin_xia', '養心莫善於寡欲', '養心莫善於寡欲', '盡心下35；寡欲'),
    ('q067', 'mengzi_jinxin_xia', '說大人，則藐之', '說大人，則藐之', '盡心下34；說大人則藐之'),
    ('q068', 'mengzi_jinxin_xia', '可欲之謂善', '聖而不可知之之謂神', '盡心下25；善信美大聖神'),
    ('q069', 'mengzi_jinxin_xia', '逃墨必歸於楊', '逃楊必歸於儒', '盡心下26；逃墨歸楊'),
    ('q070', 'mengzi_jinxin_xia', '諸侯之寶三', '政事', '盡心下28；諸侯之寶三'),
    ('q071', 'mengzi_jinxin_xia', '由堯、舜至於湯', '則亦無有乎爾', '盡心下38；五百年之傳'),
    # ── 《史記》 ──────────────────────────────────────
    ('q072', 'shiji_mengzi_xunqing', '孟軻，騶人也', '作孟子七篇', '史記卷74；孟子小傳'),
    ('q073', 'shiji_mengzi_xunqing', '太史公曰：余讀孟子書', '好利之獘何以異哉', '史記卷74；太史公曰'),
    # ── 趙岐《孟子題辭》（附孫奭疏） ──────────────────
    ('q074', 'mengzi_zhushu_tici', '孟子，鄒人也，名軻，字則未聞也', '今鄒縣是也', '題辭；姓字與鄒'),
    ('q075', 'mengzi_zhushu_tici', '孟子生有淑質', '尤長於《詩》、《書》', '題辭；幼學與長師子思'),
    ('q076', 'mengzi_zhushu_tici', '又有《外書》四篇', '後世依放而託之者也', '題辭；外書四篇'),
    ('q077', 'mengzi_zhushu_tici', '孝文皇帝欲廣遊學之路', '皆置博士', '題辭；漢文帝置孟子博士'),
    # ── 目錄 ──────────────────────────────────────────
    ('q078', 'hanshu_yiwenzhi', '孟子十一篇', '孟子十一篇', '漢書藝文志；儒家著錄'),
    ('q079', 'suishu_jingjizhi_3', '孟子十四卷齊卿孟軻撰趙岐注', '孟子十四卷齊卿孟軻撰趙岐注', '隋書經籍志三；趙岐注本'),
    # ── 制度層 ────────────────────────────────────────
    ('q080', 'songshi_lizhi_8', '詔封孟軻鄒國公', '以孟子配食', '宋史禮志；封鄒國公與配食'),
    ('q081', 'songshi_lizhi_8', '咸淳三年', '為配位', '宋史禮志；四配位次'),
    ('q082', 'mingshi_lizhi_4', '五年，罷孟子配享', '配享如故', '明史禮志；洪武罷配享與復'),
    ('q083', 'mingshi_lizhi_4', '其四配稱復聖顏子', '亞聖孟子', '明史禮志；嘉靖四配稱號'),
    ('q084', 'mingshi_qiantang', '帝嘗覽《孟子》', '孟子節文', '明史錢唐傳；罷配享與節文'),
    # ── 朱子與韓愈 ────────────────────────────────────
    ('q085', 'sishu_mengzi_xushuo', '漢書注云：「字子車', '未知是否？', '朱子孟子序說；字子車／子輿與親受業子思之疑'),
    ('q086', 'sishu_mengzi_xushuo', '趙氏曰：「凡二百六十一章', '三萬四千六百八十五字', '朱子序說引趙岐；章數字數'),
    ('q087', 'sishu_mengzi_xushuo', '韓子曰：「堯以是傳之舜', '不得其傳焉', '朱子序說引韓愈道統'),
    ('q088', 'sishu_dufa', '學者當以《論語》、《孟子》為本', '可不治而明矣', '朱子讀論語孟子法引程子'),
    ('q089', 'hanyu_yuandao', '堯以是傳之舜', '不得其傳焉', '韓愈原道；道統'),
    # ── 漢代批評 ──────────────────────────────────────
    ('q090', 'lunheng_cimeng', '孟子見梁惠王', '何必曰利', '論衡刺孟；四庫本無句讀'),
    ('q091', 'lunheng_cimeng', '夫利有二', '違道理之實也', '論衡刺孟；利有二說'),
    ('q092', 'xunzi_feishierzi', '子思唱之，孟軻和之', '子思唱之，孟軻和之', '荀子非十二子；底本夾楊倞注，只取正文'),
    ('q093', 'xunzi_feishierzi', '是則子思、孟軻之罪也', '是則子思、孟軻之罪也', '荀子非十二子；罪子思孟軻'),
    ('q094', 'hanfeizi_xianxue', '故孔、墨之後，儒分爲八', '皆自謂真孔、墨', '韓非子顯學；儒分為八'),
    # ── 孟母與後世 ────────────────────────────────────
    ('q095', 'lienvzhuan_juan1', '其舍近墓', '遂居之', '列女傳；孟母三遷'),
    ('q096', 'lienvzhuan_juan1', '孟母以刀斷其織', '若吾斷斯織也', '列女傳；斷織'),
    ('q097', 'dai_zhen_mengzi', '理也者，情之不爽失也', '未有情不得而理得者也', '孟子字義疏證；理即情之不爽失'),
    ('q098', 'dai_zhen_mengzi', '人死於法', '其誰憐之', '孟子字義疏證；死於理'),
    ('q099', 'dai_zhen_mengzi', '以我之情絜人之情', '而無不得其平', '孟子字義疏證；以情絜情'),
    ('q100', 'zouxian_mengzimiao_bei', '宋元豐六年', '詔追封鄒國公', '鄒縣孟子廟碑；元豐六年追封'),
    ('q102', 'mengzi_gaozi_shang', '心之官則思', '不思則不得也', '告子上15；大體小體'),
    ('q103', 'mengzi_lilou_xia', '君之視臣如手足', '則臣視君如寇讎', '離婁下3；君臣相對'),
    ('q104', 'mengzi_wanchang_shang', '故說詩者', '是為得之', '萬章上4；以意逆志'),
    ('q105', 'mengzi_tengwengong_xia', '予豈好辯哉', '予不得已也', '滕文公下9；好辯之不得已'),
    ('q106', 'mengzi_tengwengong_shang', '方里而井', '同養公田', '滕文公上3；井田'),
    ('q107', 'mengzi_gaozi_xia', '白圭曰：「吾欲二十而取一', '大貉、小貉也', '告子下10；什一之征'),
    ('q108', 'mengzi_tengwengong_xia', '後車數十乘', '不以泰乎', '滕文公下4；後車從者'),
    ('q109', 'jiutangshu_liyi_4', '以顏子亞聖', '以書于石', '舊唐書；顏子亞聖之稱'),
    ('q110', 'songshi_lizhi_8', '詔以樂正子配享', '子叔承陽伯', '宋史；政和五年孟子廟從祀名單'),
    ('q111', 'mengzi_gaozi_xia', '今之事君者', '是輔桀也', '告子下9；今之所謂良臣，古之所謂民賊'),
    ('q112', 'sishu_mengzi_xushuo', '按史記：「梁惠王之三十五年乙酉', '又未知孰是也', '朱子孟子序說；至梁與伐燕年代兩說'),
    ('q113', 'mengzi_zhushu_tici', '可謂直而不倨，曲而不屈，命世亞聖之大才者也', '命世亞聖之大才者也', '趙岐題辭；亞聖之稱'),
    ('q114', 'mengzi_gongsunchou_xia', '千里而見王，是予所欲也', '予不得已也', '公孫丑下12；去齊'),
    ('q115', 'mengzi_jinxin_shang', '天下有道，以道殉身', '未聞以道殉乎人者也', '盡心上42；以身殉道'),
    ('q116', 'mengzi_gaozi_shang', '心之所同然者，何也', '聖人先得我心之所同然耳', '告子上7；心之所同然者理也義也'),
    ('q101', 'zouxian_mengzimiao_bei', '其命劉三吾節文者', '訕上之端爾', '鄒縣孟子廟碑；劉三吾節文'),
]


def key(s):
    """Normalise whitespace and punctuation for containment checks."""
    import re
    return re.sub(r'[\s\u3000，。、；：！？「」『』（）〈〉《》·．,.;:!?()\[\]"\'-]', '', s)


def main():
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    out = []
    problems = []
    for qid, k, start, end, note in SPECS:
        path = os.path.join(SRC, k + '.txt')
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
        out.append({
            'id': qid, 'key': k, 'note': note, 'quote': quote,
            'chars': len(quote), 'sha256': __import__('hashlib').sha256(quote.encode('utf-8')).hexdigest(),
            'snapshot_revid': manifest[k].get('revid'),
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
