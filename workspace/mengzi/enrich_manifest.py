# -*- coding: utf-8 -*-
"""Add sha256 / evidence_tier / usable_for_quotes to manifest.json."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
MAN = os.path.join(HERE, 'manifest.json')

TIER = {
    'mengzi_lianghuiwang_shang': 'A', 'mengzi_lianghuiwang_xia': 'A',
    'mengzi_gongsunchou_shang': 'A', 'mengzi_gongsunchou_xia': 'A',
    'mengzi_tengwengong_shang': 'A', 'mengzi_tengwengong_xia': 'A',
    'mengzi_lilou_shang': 'A', 'mengzi_lilou_xia': 'A',
    'mengzi_wanchang_shang': 'A', 'mengzi_wanchang_xia': 'A',
    'mengzi_gaozi_shang': 'A', 'mengzi_gaozi_xia': 'A',
    'mengzi_jinxin_shang': 'A', 'mengzi_jinxin_xia': 'A',
    'shiji_mengzi_xunqing': 'A', 'hanshu_yiwenzhi': 'A',
    'suishu_jingjizhi_3': 'B', 'jiutangshu_liyi_4': 'A',
    'songshi_lizhi_8': 'A', 'mingshi_lizhi_4': 'A', 'mingshi_qiantang': 'A',
    'mengzi_zhushu_tici': 'B', 'mengzi_zhushu_juan01': 'B',
    'sishu_mengzi_xushuo': 'B', 'sishu_dufa': 'B',
    'lunheng_cimeng': 'B', 'hanyu_yuandao': 'A',
    'dai_zhen_mengzi': 'B', 'lienvzhuan_juan1': 'B',
    'zouxian_mengzimiao_bei': 'B', 'xunzi_feishierzi': 'A',
    'hanfeizi_xianxue': 'A',
}
# 四庫本《隋書》代本有諱字／OCR 缺陷：可引但須逐條說明代本問題
ISOLATED = set()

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
    item['usable_for_quotes'] = key not in ISOLATED
    item.setdefault('edition_note', '')
json.dump(manifest, open(MAN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('enriched', len(manifest))
