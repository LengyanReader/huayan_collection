# -*- coding: utf-8 -*-
"""Probe rendered text of 荀子集解 and 楊倞注 white-text pages."""
import re
import sys
from html.parser import HTMLParser

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-xunzi-research/0.1'
S = requests.Session()
S.proxies.update(PROXY)
S.headers.update({'User-Agent': UA})


class Text(HTMLParser):
    SKIP = {'script', 'style', 'sup'}
    BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'table'}

    def __init__(self):
        super().__init__()
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        if tag in self.BLOCK:
            self.out.append('\n')

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.out.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def parse(title):
    r = S.get('https://zh.wikisource.org/w/api.php',
              params={'action': 'parse', 'page': title, 'prop': 'text',
                      'format': 'json', 'formatversion': '2',
                      'disableeditsection': '1'}, timeout=180)
    d = r.json()
    html = d['parse']['text']
    p = Text()
    p.feed(html)
    t = ''.join(p.out)
    t = re.sub(r'[ \t\u00a0]+', ' ', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t


t = parse('荀子集解/卷一')
print('LEN', len(t))
print(t[:1600])
print('...TAIL...')
print(t[-600:])

print('\n=== 荀子/勸學篇 stripped')
r = S.get('https://zh.wikisource.org/w/index.php',
          params={'title': '荀子/勸學篇', 'action': 'raw'}, timeout=120)
wt = r.text
wt = re.sub(r'\{\{\*\|.*?\}\}', '', wt, flags=re.S)
wt = re.sub(r'\{\{[^{}]*\}\}', '', wt)
wt = re.sub(r'-\{([^{}|]*)\}-', r'\1', wt)
wt = re.sub(r"'''?", '', wt)
print(wt[:900])
