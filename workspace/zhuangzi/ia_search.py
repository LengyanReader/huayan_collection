# -*- coding: utf-8 -*-
"""Probe Internet Archive for candidate primary/secondary editions."""
import json
import sys
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')
PROXY = 'http://127.0.0.1:7890'
opener = urllib.request.build_opener(
    urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY}))

TERMS = [
    '莊子集釋', '莊子集解', '南華真經', '南華真經註疏', '莊子翼',
    '莊子口義', '莊子內篇註', '莊子通', '莊子解', '莊子注',
    '莊子解故', '正統道藏', '郭象', '成玄英', '王先謙 莊子',
    '船山遺書', '唐會要', '舊唐書', '宋史', '隋書', '新唐書',
    '通志', '漢書', '史記', '世說新語', '朱子語類', '荀子',
    '淮南子', '阮籍集', '文選',
]


def search(term, rows=8):
    q = 'title:(%s)' % term
    url = ('https://archive.org/advancedsearch.php?q=%s'
           '&fl%%5B%%5D=identifier&fl%%5B%%5D=title&fl%%5B%%5D=year'
           '&fl%%5B%%5D=mediatype&rows=%d&page=1&output=json'
           % (urllib.parse.quote(q), rows))
    with opener.open(url, timeout=40) as r:
        data = json.load(r)
    return data['response']['docs']


for term in TERMS:
    try:
        docs = search(term)
    except Exception as e:
        print('##', term, 'ERR', e)
        continue
    print('##', term, len(docs))
    for d in docs:
        print('  %-22s %-6s %s' % (d.get('identifier'), d.get('year', ''),
                                   (d.get('title') or '')[:60]))
