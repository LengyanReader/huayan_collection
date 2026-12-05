# -*- coding: utf-8 -*-
"""Add sha256 / evidence_tier to the Laozi manifest and split 王弼/河上公 經文·注."""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
MAN = os.path.join(HERE, 'manifest.json')

TIER = {
    # 白文與版本（一手文本）
    'laozi_huijiao': 'A', 'laozi_wangbi': 'A', 'laozi_heshang_shang': 'A',
    'laozi_heshang_de': 'A', 'laozi_boshu_jiaoben': 'A', 'laozi_boshu_jia': 'A',
    'laozi_boshu_yi': 'A', 'laozi_guben': 'A', 'laozi_daozang': 'A',
    'laozi_zhigui_1': 'B', 'laozi_xianger': 'A',
    # 史傳、目錄、思想史
    'shiji_laozi': 'A', 'shiji_kongzi': 'A', 'shiji_taishigong': 'A',
    'hanshu_yiwenzhi': 'A', 'suishu_jingjizhi_3': 'B', 'liji_zengziwen': 'A',
    'zhuangzi_tianxia': 'A', 'xunzi_tianlun': 'A', 'hanfei_jielao': 'A',
    'hanfei_yulao': 'A', 'huainanzi_daoying': 'A', 'hanyu_yuandao': 'A',
    'zhuzi_yulei_125': 'B',
    # 宗教化
    'laoziming': 'A', 'liexianzhuan_shang': 'B', 'shenxianzhuan_1': 'B',
    'weishu_shilao': 'A', 'youlongzhuan': 'B', 'taishang_hunyuan': 'B',
    'qingjingjing': 'A', 'ganyingpian': 'A', 'houhanshu_xiangkai': 'A',
    'yuanshi_shilao': 'A',
    # 制度
    'jiutangshu_liyi_4': 'A', 'jiutangshu_xuanzong': 'A',
    'xintangshu_xuanju': 'A', 'tanghuiyao_50': 'A', 'songshi_lizhi_8': 'A',
    'songshi_zhenzong': 'A', 'mingshi_lizhi_4': 'A',
    # 注本
    'tang_xuanzong_zhu': 'B', 'song_huizong_zhu': 'B', 'ming_taizu_zhu': 'B',
    'hanshan_shang': 'B', 'hanshan_xia': 'B', 'jiaohong_1': 'B',
    'wangfuzhi_yan': 'B',
}

NOTES = {
    'laozi_wangbi': '王弼注本；經文與注文以「:{{*|…}}」分行，已另出經文節本 wangbi_jing。',
    'laozi_heshang_shang': '河上公章句道經；經文、注文分行，已另出 jing / zhu 節本。',
    'laozi_heshang_de': '河上公章句德經；同上。',
    'laozi_xianger': '敦煌殘卷，卷首缺，起於第三章；□為闕文，照錄。',
    'laozi_boshu_jiaoben': '帛書甲乙本合校補缺本，用字作「无」「亓」，字距以空格分行，照錄。',
    'laozi_huijiao': '匯校版，正文間夾「一作…」校記，引用時只取正文，校記另標。',
    'laozi_guben': '傅奕校定古本篇，附章數字數；章次與通行本有出入，照錄。',
    'laozi_daozang': '《正統道藏》洞神部本文類白文，無句讀，本文所加標點已注明。',
    'suishu_jingjizhi_3': '四庫本，有諱字與 OCR 殘損；只引可判讀片段。',
    'weishu_shilao': '四庫本《魏書·釋老志》，有諱字；只引可判讀片段。',
    'youlongzhuan': '《正統道藏》本，原有的 #1 #2 校記序號已剔除。',
    'taishang_hunyuan': '《正統道藏》本老子傳記，神話層材料。',
    'zhuzi_yulei_125': '朱子語類老子門；四庫本闕卷，用通行排印本代本。',
}


def strip_markup(line):
    line = re.sub(r'^[\s:*#]+', '', line)
    line = re.sub(r'-\{(.*?)\}-', r'\1', line)
    return line.strip()


def split_jing_zhu(key):
    wp = os.path.join(SRC, key + '.wiki.txt')
    if not os.path.isfile(wp):
        return
    raw = open(wp, encoding='utf-8').read()
    jing, zhu = [], []
    for line in raw.splitlines():
        s = line.strip()
        m = re.match(r'^:\{\{\*\|(.*)\}\}$', s)
        if m:
            body = m.group(1).strip()
            if body:
                zhu.append(body)
            continue
        if not s:
            continue
        if s.startswith('{{') or s.startswith('|') or s.startswith('}}'):
            continue
        if s.startswith(':'):
            continue
        if s.startswith('='):
            jing.append(s)
            zhu.append(s)
            continue
        if s.startswith('<!--') or s.startswith('Category:'):
            continue
        jing.append(strip_markup(s))
    open(os.path.join(SRC, key + '_jing.txt'), 'w', encoding='utf-8').write('\n'.join(jing) + '\n')
    open(os.path.join(SRC, key + '_zhu.txt'), 'w', encoding='utf-8').write('\n'.join(strip_markup(x) for x in zhu) + '\n')
    print('split', key, len(jing), 'jing lines,', len(zhu), 'zhu lines')


manifest = json.load(open(MAN, encoding='utf-8'))
for key, item in manifest.items():
    reg = {}
    for suffix in ('txt', 'wiki.txt'):
        path = os.path.join(SRC, '%s.%s' % (key, suffix))
        if os.path.isfile(path):
            h = hashlib.sha256()
            with open(path, 'rb') as fh:
                for block in iter(lambda: fh.read(1 << 20), b''):
                    h.update(block)
            reg[suffix] = h.hexdigest()
            if suffix == 'txt':
                item['chars'] = len(open(path, encoding='utf-8').read())
    item['sha256'] = reg
    item['evidence_tier'] = TIER.get(key, 'B')
    item['usable_for_quotes'] = True
    item['edition_note'] = NOTES.get(key, '')
json.dump(manifest, open(MAN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('enriched', len(manifest))

for k in ('laozi_wangbi', 'laozi_heshang_shang', 'laozi_heshang_de'):
    split_jing_zhu(k)
