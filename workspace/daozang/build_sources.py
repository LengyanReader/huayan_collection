# -*- coding: utf-8 -*-
"""Build workspace/daozang/sources from the raw exports under workspace/daojia."""
import json
import os
import re
import shutil
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
NS = '{http://www.mediawiki.org/xml/export-0.11/}'


def clean(t):
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    for _ in range(4):
        t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.replace('&nbsp;', ' ')


os.makedirs(SRC, exist_ok=True)

# 1) 正統道藏 catalogue
shutil.copyfile(os.path.join(HERE, '..', 'daojia', 'sources', '正統道藏.txt'),
                os.path.join(SRC, 'zhengtong_daozang_catalog.txt'))

# 2) 萬曆續道藏 + 道藏闕經目録 from export3 / export
for xml_name, wanted in [('daozang_export3.xml', ['萬曆續道藏']),
                         ('daozang_export.xml', ['正統道藏/道藏闕經目録'])]:
    path = os.path.join(HERE, '..', 'daojia', 'sources', xml_name)
    if not os.path.exists(path):
        continue
    root = ET.parse(path).getroot()
    for p in root.findall(NS + 'page'):
        title = p.findtext(NS + 'title')
        if title not in wanted:
            continue
        body = clean(p.find('.//' + NS + 'text').text or '')
        name = 'wanli_xudaozang_catalog.txt' if '萬曆' in title else 'daozang_quejing_mulu.txt'
        with open(os.path.join(SRC, name), 'w', encoding='utf-8') as fh:
            fh.write(body)
        print('wrote', name, len(body))

# 3) 四庫總目 卷146 道家類（含道藏目錄詳註提要）
root = ET.parse(os.path.join(HERE, '..', 'daojia', 'sources', 'siku_zongmu_146.xml')).getroot()
body = clean(root.find('.//' + NS + 'text').text)
with open(os.path.join(SRC, 'siku_zongmu_146_daojia.txt'), 'w', encoding='utf-8') as fh:
    fh.write(body)
print('siku', len(body))

# 4) 道教宗源（附於道藏闕經目録之後，三洞四輔十二類之自述）
root2 = ET.parse(os.path.join(HERE, '..', 'daojia', 'sources', 'daozang_export2.xml')).getroot()
for p in root2.findall(NS + 'page'):
    if p.findtext(NS + 'title') == '正統道藏/道教宗源':
        zy = clean(p.find('.//' + NS + 'text').text or '')
        with open(os.path.join(SRC, 'daojiao_zongyuan.txt'), 'w', encoding='utf-8') as fh:
            fh.write(zy)
        print('zongyuan', len(zy))

# 5) 抽出兩段關鍵提要，便於逐字引用
def slice_between(t, start, end=None):
    i = t.find(start)
    if i < 0:
        return ''
    j = t.find(end, i) if end else len(t)
    return t[i:j]


xiangzhu = slice_between(body, '明道士白雲霽撰。', '──右“道家類”')
yunji = slice_between(body, '君房主其事。', '===《[[悟真篇注疏]]》')
xiao_xu = slice_between(body, '後世神怪之跡', '===《[[陰符經解]]》')
with open(os.path.join(SRC, 'siku_daozang_mulu_tiyao.txt'), 'w', encoding='utf-8') as fh:
    fh.write(xiangzhu.strip())
with open(os.path.join(SRC, 'siku_yunji_tiyao.txt'), 'w', encoding='utf-8') as fh:
    fh.write(yunji.strip())
with open(os.path.join(SRC, 'siku_daojia_xiaoxu.txt'), 'w', encoding='utf-8') as fh:
    fh.write(xiao_xu.strip())
print('tiyao', len(xiangzhu), 'yunji', len(yunji), 'xiaoxu', len(xiao_xu))

# manifest
manifest = {}
for f in sorted(os.listdir(SRC)):
    p = os.path.join(SRC, f)
    manifest[f] = {'chars': len(open(p, encoding='utf-8').read()), 'bytes': os.path.getsize(p)}
json.dump(manifest, open(os.path.join(HERE, 'source_manifest.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print(json.dumps(manifest, ensure_ascii=False, indent=1))
