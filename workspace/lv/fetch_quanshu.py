# -*- coding: utf-8 -*-
"""Fetch rendered text of 呂祖全書 (32卷本) pages that are transclusion stubs."""
import datetime
import json
import os
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-lv-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

PAGES = [
    ('quanshu_xu', '呂祖全書 (32卷本)/序', '清《呂祖全書》三十二卷本卷首序'),
    ('quanshu_fanli', '呂祖全書 (32卷本)/凡例', '清《呂祖全書》三十二卷本〈凡例〉'),
    ('quanshu_01', '呂祖全書 (32卷本)/卷一', '清《呂祖全書》三十二卷本卷一（本傳、事蹟）'),
    ('quanshu_29', '呂祖全書 (32卷本)/卷二十九', '清《呂祖全書》三十二卷本卷二十九'),
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})
mpath = os.path.join(HERE, 'manifest.json')
manifest = json.load(open(mpath, encoding='utf-8'))


class HtmlText:
    def __init__(self):
        from html.parser import HTMLParser

        class _P(HTMLParser):
            SKIP = {'script', 'style', 'sup', 'small'}
            BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4',
                     'h5', 'table', 'dl', 'dt', 'dd'}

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

        self._p = _P()

    def feed(self, html):
        import re
        self._p.feed(html)
        t = ''.join(self._p.out)
        t = re.sub(r'[ \t\u00a0]+', ' ', t)
        lines = [l.strip() for l in t.split('\n')]
        lines = [l for l in lines if l]
        t = '\n\n'.join(lines)
        t = re.sub(r'\n{3,}', '\n\n', t)
        return t.strip()


def get(params, tries=6):
    for attempt in range(tries):
        try:
            r = sess.get(API, params=params, timeout=240)
            if r.status_code == 200:
                return r.json()
            print('   status', r.status_code)
        except Exception as e:
            print('   err', type(e).__name__)
        time.sleep(6 * (attempt + 1))
    return None


for key, title, edition in PAGES:
    d = get({'action': 'parse', 'page': title, 'prop': 'text|revid',
             'format': 'json', 'formatversion': '2', 'disableeditsection': '1'})
    if not d or 'parse' not in d:
        print('MISS', key)
        continue
    txt = HtmlText().feed(d['parse']['text'])
    if len(txt) < 200:
        print('EMPTY', key, len(txt))
        continue
    open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8', newline='\n').write(txt)
    manifest[key] = {
        'title': title,
        'url': 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_')),
        'revid': d['parse'].get('revid'),
        'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
        'chars': len(txt), 'edition': edition, 'evidence_tier': 'B',
        'usable_for_quotes': True,
        'edition_note': '頁面為 PDF 轉錄之包夾（pages index），此為解析後全文；未與影本逐葉目驗。',
        'method': 'parse',
    }
    print('OK', key, len(txt))
    json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(3)
