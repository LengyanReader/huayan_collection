# -*- coding: utf-8 -*-
"""Build quotes.yaml by *slicing* exact spans out of the local snapshots.

Each entry is (id, key, start-marker, end-marker, note).  The quote text is
copied character-for-character from the snapshot between the first occurrence
of start-marker and the next occurrence of end-marker (inclusive).  This
guarantees the registry is verbatim rather than retyped from memory.
"""
import json
import os
import sys

import yaml

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')

SPECS = [
    # 《論語》：語錄層
    ('q001', 'lunyu_01', '學而時習之', '不亦說乎？', '學而；開篇首句，學而時習'),
    ('q002', 'lunyu_02', '吾十有五而志于學', '不踰矩。', '爲政；自述進學次第，非生而知之'),
    ('q003', 'lunyu_02', '爲政以德', '眾星共之。', '爲政；德與刑政對舉'),
    ('q004', 'lunyu_02', '學而不思則罔', '思而不學則殆。', '爲政；學思相須'),
    ('q005', 'lunyu_03', '人而不仁，如禮何', '如樂何？', '八佾；禮樂以仁爲本'),
    ('q006', 'lunyu_04', '吾道一以貫之', '一以貫之。', '里仁；一貫之語，曾子以忠恕解之'),
    ('q007', 'lunyu_05', '夫子之文章', '不可得而聞也。', '公冶長；子貢言性與天道不可得聞'),
    ('q008', 'lunyu_06', '質勝文則野', '然後君子。', '雍也；文質相濟'),
    ('q009', 'lunyu_06', '夫仁者，己欲立而立人', '己欲達而達人。', '雍也；仁之方在推己'),
    ('q010', 'lunyu_06', '務民之義，敬鬼神而遠之', '可謂知矣。', '雍也；鬼神置於民義之後'),
    ('q011', 'lunyu_07', '述而不作', '竊比於我老彭。', '述而；自定位爲述者'),
    ('q012', 'lunyu_07', '自行束脩以上', '吾未嘗無誨焉。', '述而；受教之門檻極低'),
    ('q013', 'lunyu_07', '不憤不啟', '則不復也。', '述而；啟發式教學的條件'),
    ('q014', 'lunyu_07', '子不語', '神。', '述而；不語怪力亂神'),
    ('q015', 'lunyu_09', '吾少也賤', '不多也！', '子罕；少賤多能鄙事'),
    ('q016', 'lunyu_09', '夫子循循然善誘人', '約我以禮。', '子罕；顏淵記夫子教法'),
    ('q017', 'lunyu_11', '季路問事鬼神', '焉知死？', '先進；事人與事鬼、生與死的次序'),
    ('q018', 'lunyu_12', '克己復禮爲仁', '而由人乎哉？', '顏淵；問仁，仁在由己'),
    ('q019', 'lunyu_13', '名不正，則言不順', '無所措手足。', '子路；正名與政事秩序'),
    ('q020', 'lunyu_15', '有教無類。', '有教無類。', '衞靈公；教學不分族類'),
    ('q021', 'lunyu_17', '性相近也，習相遠也。', '習相遠也。', '陽貨；性習之辨，非性善論'),
    ('q022', 'lunyu_19', '仕而優則學，學而優則仕。', '學而優則仕。', '子張；子夏語，仕學相資'),
    # 《史記》：西漢整合層
    ('q030', 'shiji_kongzi_shijia_dj', '孔子生魯昌平鄉陬邑', '曰孔防叔。', '孔子世家；籍貫與先世'),
    ('q031', 'shiji_kongzi_shijia_dj', '孔子為兒嬉戲', '設禮容。', '孔子世家；幼時設禮容'),
    ('q032', 'shiji_kongzi_shijia_dj', '孔子貧且賤', '而畜蕃息。', '孔子世家；早年爲吏'),
    ('q033', 'shiji_kongzi_shijia_dj', '孔子攝相事', '請具左右司馬。', '孔子世家；夾谷之會'),
    ('q034', 'shiji_kongzi_shijia_dj', '定公十三年夏', '將墮三都。', '孔子世家；墮三都之議'),
    ('q035', 'shiji_kongzi_shijia_dj', '孔子之去魯凡十四歲', '而反乎魯。', '孔子世家；周遊年數'),
    ('q036', 'shiji_kongzi_shijia_dj', '孔子年七十三', '四月己丑卒。', '孔子世家；卒年'),
    ('q037', 'shiji_kongzi_shijia_dj', '乃因史記作春秋', '十二公。', '孔子世家；作春秋的漢代敘事'),
    # 《左傳》《春秋經》：春秋人物層與經文
    ('q040', 'zuozhuan_ding', '公會齊侯于祝其', '孔丘相', '定公十年；夾谷之會，孔丘爲相禮者'),
    ('q041', 'zuozhuan_ai', '西狩于大野', '然後取之', '哀公十四年；獲麟與仲尼觀之'),
    ('q042', 'zuozhuan_ai', '公誄之曰', '尼父無自律', '哀公十六年；哀公誄孔丘'),
    ('q043', 'chunqiu_ai', '十有四年春，西狩獲麟。', '西狩獲麟。', '哀公十四年經文；春秋絕筆之說所本'),
    # 《禮記·檀弓》：卒與門人
    ('q044', 'liji_tangong_shang', '孔子蚤作', '哲人其萎乎！', '檀弓上；臨終之歌'),
    ('q045', 'liji_tangong_shang', '孔子之喪，門人疑所服', '門人疑所服。', '檀弓上；門人喪服之議'),
    # 目錄與傳承
    ('q046', 'hanshu_yiwenzhi', '《論語》者，孔子應答弟子時人', '故謂之論語。', '藝文志；論語名義與編纂'),
    ('q047', 'suishu_jingjizhi_1', '其齊人傳者二十二篇', '魯人傳者二十篇', '經籍志；齊論魯論篇數（四庫本無句讀）'),
    # 制度性形象
    ('q048', 'jiutangshu_liyi', '夫子既稱先聖', '可追諡為文宣王。', '舊唐書；開元二十七年追諡'),
    ('q049', 'songshi_lizhi', '至聖文宣王', '設從祀', '宋史；宋世廟祀與從祀'),
    # 後世材料層
    ('q050', 'kongzi_jiayu_01', '孔子初仕為中都宰', '為中都宰', '家語·相魯；魏晉傳本，只作後世材料'),
    # 批二：弟子、六經、《春秋》三說、文本史、出土、後世形象
    ('q060', 'mengzi_tengwengong_xia', '孔子懼，作《春秋》', '罪我者，其惟《春秋》乎！', '滕文公下；戰國儒家的「作春秋」說'),
    ('q061', 'shiji_zhongni_dizi_dj', '受業身通者七十有七人', '億則屢中。', '仲尼弟子列傳開篇；四科名單與評語'),
    ('q062', 'lunyu_11', '德行：顏淵、閔子騫', '文學：子游、子夏。', '先進；四科十哲的另一版本'),
    ('q063', 'lunyu_06', '有顏回者，好學', '未聞好學者也。', '雍也；顏回好學，不遷怒不貳過'),
    ('q064', 'shiji_kongzi_shijia_dj', '孔子以詩書禮樂敎', '七十有二人。', '孔子世家；三千與七十二之數'),
    ('q065', 'shiji_kongzi_shijia_dj', '孔子晚而喜《易》', '韋編三絕。', '孔子世家；晚喜易與序彖繫象之說'),
    ('q066', 'shiji_kongzi_shijia_dj', '《詩》有之：「高山仰止', '可謂至聖矣！', '孔子世家太史公曰；西漢的「至聖」評語'),
    ('q067', 'hanshu_yiwenzhi', '仲尼思存前聖之業', '明夫子不以空言說經也。', '藝文志春秋類敘；孔子與左丘明觀史記之說'),
    ('q068', 'suishu_jingjizhi_1', '論語者孔子弟子所錄', '謂之論語', '經籍志；論語名義與漢初齊魯之說（四庫本無句讀）'),
    ('q069', 'suishu_jingjizhi_1', '張禹本授魯論', '號張侯論', '經籍志；張侯論之成立（四庫本無句讀）'),
    ('q070', 'lunyu_zhushu_01_c', '敘曰：漢中壘校尉劉向言', '傳之。', '論語序；劉向言魯論二十篇為弟子所記'),
    ('q071', 'shiji_ru_lin_dj', '自孔子卒後', '子貢終於齊。', '儒林列傳；七十子散游諸侯'),
    ('q072', 'jiutangshu_liyi', '國子立周公、孔子廟', '並令置學。」', '舊唐書禮儀志；唐初立廟置學與釋奠'),
    ('q073', 'jiutangshu_liyi', '弘我王化，在乎儒術', '未有如夫子者也。', '舊唐書；開元二十七年追諡制書'),
    ('q074', 'songshi_lizhi', '大中祥符元年，封泰山', '詔追諡曰玄聖文宣王', '宋史禮志；真宗幸曲阜與玄聖文宣王之諡'),
    ('q075', 'songshi_lizhi', '熙寧七年，判國子監常秩等請立孟軻', '以為非是而止。', '宋史禮志；請追尊帝號而被禮官否決'),
    ('q076', 'lunyu_09', '文王既沒，文不在茲乎', '匡人其如予何？', '子罕；以斯文自任'),
    ('q077', 'lunyu_09', '吾自衞反魯', '雅頌各得其所。', '子罕；返魯正樂'),
    ('q078', 'shiji_kongzi_shijia_dj', '故孔子不仕，退而脩詩書禮樂', '莫不受業焉。', '孔子世家；不仕而修詩書禮樂，弟子彌衆'),
    ('q079', 'shiji_kongzi_shijia_dj', '古者詩三千餘篇', '成六藝。', '孔子世家；刪詩與成六藝的漢代敘事'),
    ('q080', 'shiji_zhongni_dizi_dj', '回年二十九，髮盡白，蚤死', '門人益親。', '仲尼弟子列傳；顏回早死'),
    ('q081', 'shiji_zhongni_dizi_dj', '孔子既沒，子夏居西河教授', '爲魏文侯師。', '仲尼弟子列傳；子夏居西河'),
    ('q082', 'shiji_zhongni_dizi_dj', '子路性鄙', '因門人請爲弟子。', '仲尼弟子列傳；子路受教之始'),
    ('q083', 'shiji_zhongni_dizi_dj', '端木賜，衞人，字子貢', '孔子常黜其辯。', '仲尼弟子列傳；子貢利口'),
    ('q084', 'zuozhuan_ai', '十有六年春', '孔丘卒', '哀公十六年經文；經記孔子之卒'),
    # 批二補：政治、和同、祭祀
    ('q085', 'lunyu_02', '道之以政，齊之以刑', '有恥且格。', '為政；德禮與刑政的次序'),
    ('q086', 'lunyu_13', '庶矣哉！', '教之。', '子路；庶、富、教三步'),
    ('q087', 'lunyu_16', '不患寡而患不均', '安無傾。', '季氏；均、和、安（語境為季氏伐顓臾）'),
    ('q088', 'lunyu_13', '君子和而不同', '同而不和。', '子路；和同之辨'),
    ('q089', 'lunyu_03', '祭如在，祭神如神在', '如不祭。', '八佾；祭如在與不與祭'),
    ('q090', 'lunyu_03', '君使臣以禮', '臣事君以忠。', '八佾；君臣的雙向義務'),
    ('q091', 'lunyu_13', '其身正，不令而行', '雖令不從。', '子路；正身與政令'),
    ('q092', 'lunyu_12', '子帥以正', '孰敢不正？', '顏淵；季康子問政，政者正也'),
    ('q093', 'lunyu_18', '鳥獸不可與同群', '丘不與易也。', '微子；長沮桀溺，孔子不從辟世'),
    ('q094', 'lunyu_18', '不仕無義', '已知之矣。', '微子；荷蓧丈人章末子路語'),
    ('q095', 'lunyu_10', '孔子於鄉黨', '唯謹爾。', '鄉黨；鄉黨與宗廟朝廷的兩種容色'),
    ('q096', 'lunyu_10', '廄焚，子退朝', '不問馬。', '鄉黨；廄焚問傷人'),
]


def slice_quote(key, start, end):
    text = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
    i = text.find(start)
    if i < 0:
        raise SystemExit('start not found: %s / %s' % (key, start))
    j = text.find(end, i)
    if j < 0:
        raise SystemExit('end not found after start: %s / %s' % (key, end))
    return text[i:j + len(end)]


def main():
    manifest = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    out = []
    for qid, key, start, end, note in SPECS:
        if key not in manifest:
            raise SystemExit('unregistered key: ' + key)
        out.append({
            'id': qid,
            'key': key,
            'text': slice_quote(key, start, end),
            'note': note,
            'evidence_tier': manifest[key]['evidence_tier'],
        })
    header = ('# 孔子專文直接引文登記\n'
              '# text 由本地快照切片生成（不手打），去空白與標點後須逐字命中快照；異體、簡繁、古今字不歸一。\n')
    body = yaml.safe_dump({'quotes': out}, allow_unicode=True, sort_keys=False, width=1000)
    open(os.path.join(HERE, 'quotes.yaml'), 'w', encoding='utf-8').write(header + body)
    print('wrote %d quotes' % len(out))
    for q in out:
        print('  %s %-24s %s' % (q['id'], q['key'], q['text'][:40]))


if __name__ == '__main__':
    main()
