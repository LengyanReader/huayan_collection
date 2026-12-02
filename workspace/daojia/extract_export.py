# -*- coding: utf-8 -*-
import re
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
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


root = ET.parse('workspace/daojia/sources/daozang_export.xml').getroot()
for p in root.findall(NS + 'page'):
    title = p.findtext(NS + 'title')
    txt = p.find('.//' + NS + 'text').text or ''
    out = 'workspace/daojia/sources/' + re.sub(r'[^0-9A-Za-z\u4e00-\u9fff]+', '_', title) + '.txt'
    body = clean(txt)
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(body)
    print('=========', title, len(body))
    print(body[:2200])
    print()
