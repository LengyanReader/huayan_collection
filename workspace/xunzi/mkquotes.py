# -*- coding: utf-8 -*-
"""Build quotes.yaml for the Xunzi article by slicing exact spans.

Each entry is (id, key, start-marker, end-marker, note).  The quoted text is
copied character-for-character from the local snapshot; variant glyphs
(爲/為、於/于、强/強 …) are matched through a small translation table but the
emitted text keeps the snapshot's own glyphs.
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
    ('q001', 'xz_06_feishierzi', '假今之世', '有人矣', '非十二子；開篇'),
    ('q002', 'xz_18_tianlun', '天行有常', '不為桀亡', '天論；天行有常'),
    ('q003', 'xz_26_xinge', '故必將有師法之化', '而歸於治', '性惡；師法之化'),
    ('q004', 'shiji_074', '荀卿，趙人', '始來游學於齊', '史記；荀卿籍貫與遊齊'),
    ('q005', 'siku_091', '況之著書', '崇禮而勸學', '四庫總目；著書主旨'),
    # ── 名相 ─────────────────────────────────────────────
    ('q006', 'xz_26_xinge', '凡性者，天之就也', '不可事', '性惡；性與僞之界'),
    ('q007', 'xz_23_lilun', '性者、本始材朴也', '文理隆盛也', '禮論；性朴僞隆'),
    ('q008', 'xz_02_xiushen', '故人無禮則不生', '國家無禮則不寧', '修身；無禮不生'),
    ('q009', 'xz_22_zhengming', '名定而實辨', '實辨', '正名；名實'),
    ('q010', 'xz_10_wangzhi', '力不若牛', '彼不能群也', '王制；人能群'),
    ('q011', 'xz_18_tianlun', '故明於天人之分', '至人矣', '天論；天人之分'),
    ('q012', 'xz_21_jiebi', '心者，形之君也', '形之君也', '解蔽；心為形君'),
    ('q013', 'xz_22_zhengming', '性之好、惡、喜、怒、哀、樂謂之情', '謂之情', '正名；性情'),
    # ── 其書與史料 ───────────────────────────────────────
    ('q014', 'liuxiang_xulu', '所校讎中', '定著三十二篇', '劉向敘錄；校定三十二篇'),
    ('q015', 'xz_yangxu', '孟軻闡其前', '荀卿振其後', '楊倞序；孟荀並稱'),
    ('q016', 'xz_yangxu', '獨《荀子》未有注解', '千載而未光焉', '楊倞序；無注之厄'),
    ('q017', 'hanshu_030', '孫卿子三十三篇', '孫卿子三十三篇', '漢書藝文志；著錄三十三篇'),
    ('q018', 'jj_00_lilue', '影鈔大字宋本', '明鍾人傑本', '集解例略；所據舊本'),
    ('q019', 'jj_00_lilue', '宋台州本', '古逸樷書之一', '集解例略；台州本與古逸叢書'),
    ('q020', 'jj_00_xu', '性惡之說非荀子本意也', '非荀子本意也', '王先謙序；為性惡辯'),
    ('q021', 'jj_00_xu', '荀子論學論治皆以禮爲宗', '莫能外', '王先謙序；禮為宗'),
    # ── 其人 ─────────────────────────────────────────────
    ('q022', 'shiji_074', '荀卿，趙人', '三為祭酒焉', '史記；趙人、稷下祭酒'),
    ('q023', 'shiji_074', '齊人或讒荀卿', '因家蘭陵', '史記；讒而適楚'),
    ('q024', 'shiji_074', '李斯嘗為弟子', '已而相秦', '史記；李斯受業'),
    ('q025', 'shiji_074', '荀卿嫉濁世之政', '序列著數萬言而卒', '史記；著書之由'),
    ('q026', 'shiji_087', '李斯者，楚上蔡人也', '學帝王之術', '史記李斯傳；從荀卿學'),
    ('q027', 'zhanguoce_chu4', '今孫子，天下賢人也', '臣竊以為不便於君', '戰國策；客說春申君'),
    ('q028', 'yantielun_04', '方李斯之相秦也', '荀卿謂之不食', '鹽鐵論毀學；荀卿不食'),
    ('q029', 'shuxue', '孫卿自爲蘭陵令', '凡十八年', '汪中；蘭陵十八年'),
    ('q030', 'shuxue', '荀子趙人名況年五十始游學來齊', '來齊', '汪中年表；生平行跡'),
    # ── 勸學與修身 ───────────────────────────────────────
    ('q031', 'xz_01_quanxue', '君子曰：學不可以已', '金就礪則利', '勸學；學不可以已'),
    ('q032', 'xz_01_quanxue', '積善成德', '聖心備焉', '勸學；積善成德'),
    ('q033', 'xz_01_quanxue', '鍥而舍之', '金石可鏤', '勸學；鍥而不舍'),
    ('q034', 'xz_01_quanxue', '君子生非異也', '善假於物也', '勸學；善假於物'),
    ('q035', 'xz_01_quanxue', '君子結於一也', '君子結於一也', '勸學；結於一'),
    ('q036', 'xz_02_xiushen', '見善，修然必以自存也', '自省也', '修身；見善自存'),
    ('q037', 'xz_02_xiushen', '君子役物', '小人役於物', '修身；役物與役於物'),
    ('q038', 'xz_03_bugou', '君子行不貴苟難', '唯其當之為貴', '不苟；貴當'),
    ('q039', 'xz_01_quanxue', '吾嘗終日而思矣', '不如登髙之博見也', '勸學；終日思不如須臾學'),
    # ── 天論 ─────────────────────────────────────────────
    ('q040', 'xz_18_tianlun', '天行有常', '不為桀亡', '天論；天行有常'),
    ('q041', 'xz_18_tianlun', '應之以治則吉', '應之以亂則凶', '天論；治亂在我'),
    ('q042', 'xz_18_tianlun', '彊本而節用', '則天不能禍', '天論；彊本節用'),
    ('q043', 'xz_18_tianlun', '星隊木鳴', '而畏之', '天論；星隊木鳴'),
    ('q044', 'xz_18_tianlun', '大天而思之', '制天命而用之', '天論；制天命'),
    ('q045', 'xz_18_tianlun', '天職既立', '夫是之謂天君', '天論；天職天君'),
    # ── 解蔽 ─────────────────────────────────────────────
    ('q046', 'xz_21_jiebi', '凡人之患，蔽於一曲', '而闇於大理', '解蔽；蔽於一曲'),
    ('q047', 'xz_21_jiebi', '人何以知道？曰：心', '虛壹而靜', '解蔽；虛壹而靜'),
    ('q048', 'xz_21_jiebi', '心未嘗不臧也', '心未嘗不臧也', '解蔽；心之臧'),
    ('q049', 'xz_21_jiebi', '人心譬如槃水', '則不足以決麤理', '解蔽；槃水之喻'),
    ('q050', 'xz_21_jiebi', '孔子仁知且不蔽', '此不蔽之福也', '解蔽；不蔽之福'),
    ('q051', 'xz_21_jiebi', '墨子蔽於用而不知文', '而不知文', '解蔽；評墨子'),
    # ── 正名 ─────────────────────────────────────────────
    ('q052', 'xz_22_zhengming', '故析辭擅作名', '謂之大姦', '正名；擅作名之罪'),
    ('q053', 'xz_22_zhengming', '約定俗成謂之宜', '謂之宜', '正名；約定俗成'),
    ('q054', 'xz_22_zhengming', '凡同類同情者', '其天官之意物也同', '正名；同類同情'),
    ('q055', 'xz_22_zhengming', '心有徵知', '而知聲可也', '正名；徵知'),
    ('q056', 'xz_22_zhengming', '名有固善', '謂之善名', '正名；善名'),
    # ── 性惡 ─────────────────────────────────────────────
    ('q057', 'xz_26_xinge', '人之性惡，其善者僞也', '其善者僞也', '性惡；開篇'),
    ('q058', 'xz_26_xinge', '今人之性，生而有好利焉', '辭讓亡焉', '性惡；順性之弊'),
    ('q059', 'xz_26_xinge', '枸木必將待檃栝', '然後直', '性惡；枸木待檃栝'),
    ('q060', 'xz_26_xinge', '「塗之人可以為禹」', '可以為禹」', '性惡；塗之人可為禹'),
    ('q061', 'xz_26_xinge', '凡禹之所以為禹者', '其可以為禹明矣', '性惡；仁義法正可知可能'),
    ('q062', 'xz_26_xinge', '化性而起僞', '僞起而生禮義', '性惡；化性起僞'),
    ('q063', 'xz_23_lilun', '性者、本始材朴也', '文理隆盛也', '禮論；性朴僞隆'),
    ('q064', 'jj_17', '僞爲也矯也', '皆謂之僞', '楊倞注性惡；僞之訓'),
    # ── 禮論 ─────────────────────────────────────────────
    ('q065', 'xz_23_lilun', '禮起於何也', '給人之求', '禮論；禮之起'),
    ('q066', 'xz_23_lilun', '人生而有欲', '則不能不争', '禮論；欲與争'),
    ('q067', 'xz_23_lilun', '先王惡其亂也', '以養人之欲', '禮論；制禮養欲'),
    ('q068', 'xz_23_lilun', '三年之喪，何也', '不可益損也', '禮論；三年之喪'),
    ('q069', 'xz_23_lilun', '禮者，謹於治生死者也', '治生死者也', '禮論；治生死'),
    ('q070', 'xz_23_lilun', '天地者，生之本也', '君師者，治之本也', '禮論；三本'),
    # ── 樂論 ─────────────────────────────────────────────
    ('q071', 'xz_20_yuelun', '夫樂者，樂也', '人情之所必不免也', '樂論；樂之情'),
    ('q072', 'xz_20_yuelun', '樂合同，禮別異', '禮別異', '樂論；合同別異'),
    ('q073', 'xz_20_yuelun', '故樂行而志清', '耳目聰明', '樂論；樂行志清'),
    ('q074', 'xz_20_yuelun', '是先王立樂之方也', '奈何', '樂論；墨子的挑戰'),
    # ── 王制與富國 ───────────────────────────────────────
    ('q075', 'xz_10_wangzhi', '水火有氣而無生', '最為天下貴也', '王制；人為天下貴'),
    ('q076', 'xz_10_wangzhi', '君者、舟也', '水則覆舟', '王制；舟水之喻'),
    ('q077', 'xz_10_wangzhi', '君人者，欲安', '莫若平政愛民矣', '王制；平政愛民'),
    ('q078', 'xz_11_fuguo', '足國之道', '節用裕民', '富國；足國之道'),
    ('q079', 'xz_11_fuguo', '故田野縣鄙者', '財之本也', '富國；財之本'),
    ('q080', 'xz_11_fuguo', '下貧則上貧', '下富則上富', '富國；上下貧富'),
    ('q081', 'xz_12_wangba', '國者，天下之利用也', '天下之利用也', '王霸；國為利器'),
    ('q082', 'xz_10_wangzhi', '人何以能群', '曰：分', '王制；群與分'),
    ('q083', 'xz_10_wangzhi', '義以分則和', '和則一', '王制；義分和'),
    # ── 議兵 ─────────────────────────────────────────────
    ('q084', 'xz_16_yibing', '凡在大王，將率末事也', '將率末事也', '議兵；將率末事'),
    ('q085', 'xz_16_yibing', '齊之技擊', '不可以遇魏氏之武卒', '議兵；齊之技擊'),
    ('q086', 'xz_16_yibing', '故兵要在乎善附民而已', '善附民而已', '議兵；兵要附民'),
    ('q087', 'xz_16_yibing', '彼仁義者', '所以修政者也', '議兵；仁義修政'),
    # ── 非十二子與儒效 ───────────────────────────────────
    ('q088', 'xz_06_feishierzi', '假今之世', '有人矣', '非十二子；開篇'),
    ('q089', 'xz_06_feishierzi', '略法先王而不知其統', '孟軻之罪也', '非十二子；子思孟軻'),
    ('q090', 'xz_06_feishierzi', '上則法舜、禹之制', '仲尼、子弓之義', '非十二子；仲尼子弓'),
    ('q091', 'xz_09_ruxiao', '不聞不若聞之', '知之不若行之', '儒效；聞見知行'),
    ('q092', 'xz_09_ruxiao', '故有俗人者', '有大儒者', '儒效；四等人品'),
    ('q093', 'xz_09_ruxiao', '故有師法者', '人之大殃也', '儒效；師法為大寶'),
    # ── 成相、賦、堯問 ───────────────────────────────────
    ('q094', 'xz_08_chengxiang', '請成相', '如瞽無相何倀倀', '成相；開篇'),
    ('q095', 'xz_08_chengxiang', '治之經，禮與刑', '禮與刑', '成相；禮刑為經'),
    ('q096', 'xz_32_fu', '爰有大物', '文理成章', '賦篇；禮賦'),
    ('q097', 'xz_30_yaowen', '堯問於舜曰', '爲之奈何', '堯問；開篇'),
    ('q098', 'xz_31_junzi', '天子無妻', '告人無匹也', '君子；天子無妻'),
    # ── 弟子與傳經 ───────────────────────────────────────
    ('q099', 'shiji_074', '李斯嘗為弟子', '已而相秦', '史記；李斯受業'),
    ('q100', 'shiji_087', '乃從荀卿學帝王之術', '學帝王之術', '史記李斯傳；帝王之術'),
    ('q101', 'shuxue', '毛詩荀卿子之傳也', '荀卿子之傳也', '汪中；毛詩之傳'),
    ('q102', 'shuxue', '魯詩荀卿子之傳也', '荀卿子之傳也', '汪中；魯詩之傳'),
    ('q103', 'shuxue', '左氏春秋荀卿子之傳也', '荀卿子之傳也', '汪中；左氏之傳'),
    ('q104', 'shuxue', '穀梁春秋荀卿子之傳也', '荀卿子之傳也', '汪中；穀梁之傳'),
    ('q105', 'shuxue', '六藝之傳賴以不絶者荀卿也', '荀卿也', '汪中；傳經之功'),
    # ── 荀學升降 ─────────────────────────────────────────
    ('q106', 'hanyu_duxun', '及得荀氏書', '大醇而小疵', '韓愈讀荀；大醇小疵'),
    ('q107', 'sushi_xunqinglun', '荀卿者，喜為異說而不讓', '敢為高論而不顧者也', '蘇軾荀卿論；異說不讓'),
    ('q108', 'zhuzi_yulei_137', '荀揚不惟說性不是', '從頭到底皆不識', '朱子語類；荀揚不識'),
    ('q109', 'siku_091', '其中最為口實者', '性惡兩篇', '四庫總目；非十二子與性惡'),
    ('q110', 'bianxunzi', '《荀子》書三十三篇', '本諸仲尼而言', '辨荀子；三十三篇'),
    ('q111', 'du_xunzi_shuhou', '孔學之流傳於後世', '亦荀卿之罪為大', '讀荀子書後；功罪並論'),
    ('q112', 'shuxue', '荀卿之學出於孔氏', '尤有功於諸經', '汪中；荀學出於孔氏'),
    ('q113', 'jj_00_xu', '荀子遭世大亂', '感激而出此也', '王先謙序；性惡出於救世'),
    ('q114', 'jj_00_xu', '余又以悲荀子術不用於當時', '為重屈也', '王先謙序；悲其術不用'),
    # ── 結論 ─────────────────────────────────────────────
    ('q115', 'xz_21_jiebi', '莊子蔽於天而不知人', '而不知人', '解蔽；評莊周'),
    ('q116', 'xz_01_quanxue', '君子之學也，入乎耳', '布乎四體', '勸學；入耳箸心'),
    ('q117', 'xz_09_ruxiao', '故聖人也者', '人之所積也', '儒效；聖人人之所積'),
    ('q118', 'xz_18_tianlun', '天有其時，地有其財', '夫是之謂能參', '天論；天時地財人治'),
]

VARIANTS = str.maketrans({
    '無': '无', '為': '爲', '真': '眞', '遊': '游', '間': '閒', '修': '脩',
    '號': '号', '於': '于', '強': '彊', '嘆': '歎', '群': '羣', '峰': '峯',
    '啟': '啓', '說': '説', '爭': '争', '偽': '僞', '暴': '曓', '青': '靑',
    '高': '髙', '教': '敎', '眾': '衆', '內': '内', '戶': '户', '考': '攷',
    '并': '竝', '並': '竝', '只': '祇',
})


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
        quote = re.sub(r'(?<!\n)\n(?!\n)', '', text[i:je]).strip()
        for bad in ('{{', '}}', '<', '>', 'FILE', 'frameless', '〔', '[[', ']]'):
            if bad in quote:
                problems.append('%s RESIDUE %r in quote' % (qid, bad))
        if len(quote) > 320:
            problems.append('%s LONG %d chars' % (qid, len(quote)))
        if 'fuzzy' in (fz1, fz2):
            problems.append('%s FUZZY %s' % (qid, ' '.join(
                x for x, f in (('start', fz1), ('end', fz2)) if f == 'fuzzy')))
        entry = manifest.get(k)
        out.append({
            'id': qid, 'key': k, 'note': note, 'quote': quote,
            'chars': len(quote),
            'sha256': hashlib.sha256(quote.encode('utf-8')).hexdigest(),
            'snapshot_revid': entry.get('revid') if entry else None,
            'evidence_tier': entry.get('evidence_tier') if entry else None,
        })
        if check:
            print('%s %-18s %4d %s ... %s' % (qid, k, len(quote),
                                              quote[:26].replace('\n', ' '),
                                              quote[-14:].replace('\n', ' ')))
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
