# -*- coding: utf-8 -*-
"""Robust wikitext cleaning shared by fetch and reclean."""
import re

ASCII_TAG = re.compile(r'</?[A-Za-z][A-Za-z0-9]*(?:\s[^>]*)?/?>|<!--.*?-->', re.S)
CJK_TITLE = re.compile(r'<(?:[^<>\n]{1,12})>')
DROP_LINE = re.compile(
    r'^\s*(←|→|卷[一二三四五六七八九十百]+|春秋繁露|董仲舒傳|五行志|食貨志|'
    r'藝文志|禮樂志|武帝紀|儒林傳|目録|目錄)\s*$')


def strip_templates(t):
    out = []
    i = 0
    n = len(t)
    while i < n:
        j = t.find('{{', i)
        if j < 0:
            out.append(t[i:])
            break
        out.append(t[i:j])
        depth = 0
        k = j
        while k < n - 1:
            if t.startswith('{{', k):
                depth += 1
                k += 2
            elif t.startswith('}}', k):
                depth -= 1
                k += 2
                if depth == 0:
                    break
            else:
                k += 1
        i = k
    return ''.join(out)


def clean_wikitext(wt):
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', wt, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = strip_templates(t)
    t = ASCII_TAG.sub('', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = re.sub(r'〔\d+〕', '', t)
    t = re.sub(r'#\d+', '', t)
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{[^{}|]*\|([^{}|]*)\}-', r'\1', t)
    def _variant(m):
        body = m.group(1)
        if body.startswith('zh:'):
            return body[3:].split('；')[0].split(';')[0]
        return body
    t = re.sub(r'-\{([^{}|]*)\}-', _variant, t)
    t = t.replace('&nbsp;', ' ')
    lines = [l.strip() for l in t.split('\n')]
    lines = [l for l in lines if l and not DROP_LINE.match(l)]
    t = '\n\n'.join(lines)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()
