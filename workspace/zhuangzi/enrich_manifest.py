# -*- coding: utf-8 -*-
"""Attach provenance metadata (tier / edition / usability) to manifest.json."""
import sys
import os
import json
import hashlib

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
MP = os.path.join(HERE, 'manifest.json')

EDITION = {
    'zz_': ('郭象注三十三篇本白文（維基文庫錄文）', 'A', True,
            '白文用字保留「爲」「无」等原字形；與註疏本代本用字（鲲/鯤）不統一，各照所據。'),
    'nanzhua_zhushu_': ('正統道藏本《南華真經註疏》（郭象註、成玄英疏）', 'B', True,
                        '經文、〔註〕、〔疏〕三段並存；標記照錄，切片引註／疏時可自標記後起切。'),
    'nanzhua_zhushu_toc': ('正統道藏本《南華真經註疏》目錄', 'C', False, '僅總目，卷次與篇目對照用，不作引文。'),
    'chengxuanying_xu': ('《南華真經疏序》，成玄英撰，全唐文卷九二三', 'B', True,
                         '記逍遙三釋（顧桐柏、支道林、穆夜），為唐代詮釋史一手材料。'),
    'wangkaiyun_xu': ('王闓運《莊子注》序，湘綺樓文集卷三（清）', 'B', True,
                      '原頁題「莊子注序」，作者王闓運；論莊老分合與歷代注家。'),
    'zhuangzi_yi_siku': ('《莊子翼》卷首，明焦竑撰，四庫全書本', 'B', True,
                         '四庫本無句讀，引文照錄；提要述焦竑體例與所引二十二家。'),
    'zhuangzi_yi_quewu': ('《莊子闕誤》，陳景元撰，附《莊子翼》卷末，四庫全書本', 'B', True,
                          '校勘記，無句讀；末附「郭象去其巧雜定為三十三篇」等語。'),
    'zhuangzi_kouyi_01': ('《莊子口義》卷一，宋林希逸撰，四庫全書本', 'B', True,
                          '四庫本無句讀，引文照錄，不加標點。'),
    'nanhua_kouyi': ('《南華真經口義》目錄，林希逸撰，正統道藏本', 'C', False, '僅目錄，不作引文。'),
    'zhuangzi_jiegu': ('《莊子解故》，章炳麟撰（民國）', 'B', True, '樸學訓詁，逐條校釋；文末署「章炳麟記」。'),
    'zhuangzi_zhangyi_xu': ('《莊子章義》序（作者未署，〔待核〕）', 'B', True,
                            '文末自稱「為《章義》凡若干卷」；述五十二篇→三十三篇與郭象刪篇。'),
    'hanshan_neipian_01': ('《莊子內篇註》卷一，明憨山德清撰', 'B', True,
                           '代本為簡體錄文，引文須轉回繁體並聲明所據；以佛解莊。'),
    'chuanshan_tong': ('《莊子通》，王夫之撰，船山遺書本', 'B', True, '內七篇通釋，清初儒者立場。'),
    'chuanshan_jie': ('《莊子解》序跋（王天泰、董思凝等），船山遺書本', 'B', True,
                      '僅得序跋，正文未得；用以說明清代刊刻與接受。'),
    'shiji_063': ('《史記》卷六三〈老子韓非列傳〉，維基文庫點校本', 'B', True,
                  '莊子最早傳記：蒙人、名周、漆園吏、與梁惠王齊宣王同時、著書十餘萬言。'),
    'hanshu_030': ('《漢書》卷三〇〈藝文志〉', 'B', True, '著錄《莊子》五十二篇，道家類。'),
    'suishu_34': ('《隋書》卷三四〈經籍志〉，四庫全書本', 'B', True, '著錄莊子講疏、義疏、南華論等。'),
    'xintangshu_059': ('《新唐書》卷五九〈藝文志〉', 'B', True, '著錄各家莊子注、南華真人道德論等。'),
    'songshi_205': ('《宋史》卷二〇五〈藝文志〉', 'B', True, '著錄宋代莊學書目。'),
    'tongzhi_067': ('《通志》卷六七〈藝文略〉，四庫全書本', 'B', True, '鄭樵著錄莊學書目，可與史志互校。'),
    'xunzi_jiebi': ('《荀子·解蔽篇》，戰國荀況撰', 'A', True, '「莊子蔽於天而不知人」最早的學術批評。'),
    'huainanzi_yaolue': ('《淮南子·要略》，西漢淮南王門下撰', 'B', True, '述道家諸書旨趣，可證漢初莊學位置。'),
    'shishuo_wenxue': ('《世說新語·文學》及劉孝標注', 'B', True,
                       '存支遁「逍遙」新義與郭象、向秀注的魏晉接受材料。'),
    'ruanji_daren': ('《大人先生傳》，阮籍撰', 'B', True, '魏晉玄學以莊子語彙造作理想人格。'),
    'zhuzi_yulei_125': ('《朱子語類》卷一二五（老莊），朱熹門人錄', 'B', True,
                        '宋儒批評莊子「荒唐」與道家「真君」封號之譏。'),
    'tanghuiyao_050': ('《唐會要》卷五〇〈尊崇道教〉', 'B', True,
                       '天寶元年二月二十二日敕：追贈莊子南華真人，書為南華真經。'),
    'jiutangshu_009': ('《舊唐書》卷九〈玄宗紀下〉', 'B', True, '天寶元年封四真人、四子書改真經。'),
    'songshi_021': ('《宋史》卷二一〈徽宗紀三〉', 'B', True, '政和至宣和間道教崇奉年序。'),
    'songshi_022': ('《宋史》卷二二〈徽宗紀四〉', 'B', True,
                    '宣和元年六月甲申：封莊周為微妙元通真君，配享混元皇帝。'),
    'lisshi_zhenxian_6': ('《歷世真仙體道通鑑》卷六，元趙道一編', 'C', True,
                          '教內仙傳：莊子師長桑公子、受號南華仙人、白日昇天；末句「宋徽亡不封微妙元通真君」顯係錄文之誤，只標不改。'),
}


def pick(key):
    for pre in sorted(EDITION, key=len, reverse=True):
        if key == pre or key.startswith(pre):
            return EDITION[pre]
    return ('（未分級）', 'C', False, '')


def main():
    man = json.load(open(MP, encoding='utf-8'))
    for key, rec in man.items():
        edition, tier, usable, note = pick(key)
        ct = open(os.path.join(OUT, key + '.txt'), encoding='utf-8').read()
        rec['edition'] = edition
        rec['evidence_tier'] = tier
        rec['usable_for_quotes'] = usable
        rec['edition_note'] = note
        rec['chars'] = len(ct)
        rec['sha256'] = hashlib.sha256(ct.encode('utf-8')).hexdigest()
    json.dump(man, open(MP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    tiers = {}
    for rec in man.values():
        tiers[rec['evidence_tier']] = tiers.get(rec['evidence_tier'], 0) + 1
    print('keys', len(man), 'tiers', tiers,
          'usable', sum(1 for r in man.values() if r['usable_for_quotes']))


if __name__ == '__main__':
    main()
