# -*- coding: utf-8 -*-
"""Fetch Zhang Sanfeng source texts from zh.wikisource.org.

Modes:
  export  plain wikitext
  parse   rendered HTML

All snapshots record surrogate URL, revid and access date.
"""
import datetime
import json
import os
import re
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zsf-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

DROP_NAMED = {'Header', 'header', 'SKQS header', 'SKQS footer', 'PD-old',
              '檢索', 'reflist', 'Reflist'}
DROP_LINE = re.compile(r'^(<noinclude>|</noinclude>|__\w+__|\[\[Category:.*\]\])$')

PAGES = [
    # 清李西月編《張三丰先生全集》（空青洞天本）
    ('zsf_qj', '張三丰先生全集', 'export',
     '清李西月編《張三丰先生全集》目錄（空青洞天本；維基文庫錄文）', 'B', True,
     '八卷本；卷首序、傳、誥命所在待核。'),
    ('zsf_qj1', '張三丰先生全集/卷1', 'export',
     '《張三丰先生全集》卷一（同上）', 'B', True, '傳、誥命、語錄。'),
    ('zsf_qj2', '張三丰先生全集/卷2', 'export',
     '《張三丰先生全集》卷二（同上）', 'B', True, ''),
    ('zsf_qj3', '張三丰先生全集/卷3', 'export',
     '《張三丰先生全集》卷三（同上）', 'B', True, ''),
    ('zsf_qj4', '張三丰先生全集/卷4', 'export',
     '《張三丰先生全集》卷四（同上）', 'B', True, '《無根樹》詞。'),
    ('zsf_qj5', '張三丰先生全集/卷5', 'export',
     '《張三丰先生全集》卷五（同上）', 'B', True, ''),
    ('zsf_qj6', '張三丰先生全集/卷6', 'export',
     '《張三丰先生全集》卷六（同上）', 'B', True, ''),
    ('zsf_qj7', '張三丰先生全集/卷7', 'export',
     '《張三丰先生全集》卷七（同上）', 'B', True, ''),
    ('zsf_qj8', '張三丰先生全集/卷8', 'export',
     '《張三丰先生全集》卷八（同上）', 'B', True, ''),
    # 單行本
    ('wugenshu', '無根樹', 'export',
     '《無根樹》二十四首（通行錄文）', 'B', True, '另有李涵虛注本。'),
    ('wugenshu_jie', '無根樹解', 'export',
     '《無根樹解》（通行錄文）', 'B', True, '註解本，作者待核。'),
    ('dadaolun', '大道論', 'export',
     '《大道論》（通行錄文）', 'B', True, ''),
    # 太極拳文獻
    ('taiji_jing', '太極拳經', 'export',
     '《太極拳經》（通行錄文）', 'C', True,
     '舊題張三丰，實出清中葉後；作武術史材料，不作本人著作。'),
    ('taiji_xiaoxu', '太極拳小序', 'export',
     '《太極拳小序》（通行錄文）', 'C', True, '同上。'),
    # 正史
    ('mingshi_299', '明史/卷299', 'export',
     '《明史》卷二百九十九〈方伎傳〉（武英殿本；維基文庫錄文）', 'B', True,
     '張三丰附見方伎傳。'),
    # 武當山志
    ('wudang_fudi', '武當福地總真集', 'export',
     '元劉道明《武當福地總真集》（正統道藏本）', 'B', True, ''),
    ('wudang_fudi_s', '武當福地總真集/卷上', 'export',
     '《武當福地總真集》卷上（同上）', 'B', True, ''),
    ('wudang_fudi_m', '武當福地總真集/卷中', 'export',
     '《武當福地總真集》卷中（同上）', 'B', True, ''),
    ('wudang_fudi_x', '武當福地總真集/卷下', 'export',
     '《武當福地總真集》卷下（同上）', 'B', True, ''),
    ('wudang_jingsheng', '武當紀勝集', 'export',
     '元《武當紀勝集》（正統道藏本）', 'B', True, ''),
    ('xuxiake_taihe', '徐霞客遊記/遊太和山日記', 'export',
     '明徐弘祖《徐霞客遊記・遊太和山日記》（通行錄文）', 'B', True,
     '天啟三年遊武當。'),
    ('gujin_wudang', '欽定古今圖書集成/方輿彙編/山川典/武當山部', 'parse',
     '《欽定古今圖書集成・山川典・武當山部》（雍正銅活字本；維基文庫錄文）', 'B', True,
     '類書彙纂，含山志、藝文。'),
    # 明人記載
    ('mingshan_43', '名山藏/卷之四十三', 'export',
     '明何喬遠《名山藏》卷四十三（崇禎刻本；維基文庫錄文）', 'B', True,
     '方伎記，含張三丰。'),
    ('mingshan_103', '名山藏/卷之一百三', 'export',
     '明何喬遠《名山藏》卷一百三（崇禎刻本；維基文庫錄文）', 'B', True,
     '方伎記，疑含張三丰，待核。'),
    ('zuihuai_13b', '罪惟錄 (四部叢刊本)/列傳卷十三上2', 'export',
     '清查繼佐《罪惟錄》列傳卷十三上之二（四部叢刊本）', 'B', True,
     '含張三丰傳，晚出，作接受史。'),
    ('zuihuai_13', '罪惟錄 (四部叢刊本)/列傳卷十三上', 'export',
     '清查繼佐《罪惟錄》列傳卷十三上（四部叢刊本）', 'B', True,
     '含張三丰傳，晚出，作接受史。'),
    ('yehuobian_b3', '萬曆野獲編/補遺三', 'export',
     '明沈德符《萬曆野獲編》補遺卷三（通行錄文）', 'B', True,
     '疑含張三丰條，待核。'),
]


def clean_wikitext(wt):
    t = wt
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'\{\{SK notes\|', '（注）', t)
    t = re.sub(r'\{\{\*\|', '（注）', t)
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{([^{}|]*)\}-', r'\1', t)

    def _tmpl(m):
        body = m.group(1)
        if '\n' in body:
            return ''
        name, sep, rest = body.partition('|')
        name = name.strip()
        if name in DROP_NAMED or name.startswith('SK '):
            return ''
        if not sep:
            return ''
        if name in ('另', '另2'):
            return rest.split('|')[0]
        parts = [p for p in rest.split('|') if p.strip()]
        return parts[-1] if parts else ''

    for _ in range(5):
        new = re.sub(r'\{\{([^{}]*)\}\}', _tmpl, t)
        if new == t:
            break
        t = new
    t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'\[\[([^\]]*)\]\]', r'\1', t)
    t = re.sub(r'^[*:#]+', '', t, flags=re.M)
    t = t.replace('&nbsp;', ' ')
    lines = [l.strip() for l in t.split('\n')]
    lines = [l for l in lines if l and not DROP_LINE.match(l)]
    t = '\n\n'.join(lines)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()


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
                if tag == 'img':
                    for name, value in attrs:
                        if name == 'alt' and value:
                            self.out.append(value)
                            break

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
        self._p.feed(html)
        t = ''.join(self._p.out)
        t = re.sub(r'[ \t\u00a0]+', ' ', t)
        lines = [l.strip() for l in t.split('\n')]
        lines = [l for l in lines if l and not DROP_LINE.match(l)]
        t = '\n\n'.join(lines)
        t = re.sub(r'\n{3,}', '\n\n', t)
        return t.strip()


def get(sess, params, tries=6):
    for attempt in range(tries):
        try:
            r = sess.get(API, params=params, timeout=180)
            if r.status_code == 200:
                return r.json()
            print('    status', r.status_code)
        except Exception as e:
            print('    err', type(e).__name__)
        time.sleep(6 * (attempt + 1))
    return None


def revid(sess, title):
    d = get(sess, {'action': 'query', 'prop': 'revisions', 'titles': title,
                   'rvprop': 'ids|timestamp', 'format': 'json',
                   'formatversion': '2'})
    try:
        return d['query']['pages'][0]['revisions'][0]['revid']
    except Exception:
        return None


def main():
    os.makedirs(OUT, exist_ok=True)
    mpath = os.path.join(HERE, 'manifest.json')
    manifest = json.load(open(mpath, encoding='utf-8')) if os.path.exists(mpath) else {}
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})

    only = set(sys.argv[1:])
    todo = [p for p in PAGES if p[0] not in manifest and (not only or p[0] in only)]
    print('todo:', len(todo))
    for n, (key, title, mode, edition, tier, usable, note) in enumerate(todo, 1):
        url = 'https://zh.wikisource.org/wiki/' + requests.utils.quote(title.replace(' ', '_'))
        if mode == 'export':
            d = get(sess, {'action': 'query', 'prop': 'revisions', 'titles': title,
                           'rvprop': 'content|ids|timestamp', 'rvslots': 'main',
                           'format': 'json', 'formatversion': '2'})
            try:
                page = d['query']['pages'][0]
                rev = page['revisions'][0]
                wt = rev['slots']['main']['content']
                rid = rev['revid']
            except Exception:
                print('MISS %-16s %s' % (key, title))
                time.sleep(3)
                continue
            txt = clean_wikitext(wt)
            open(os.path.join(OUT, key + '.wiki.txt'), 'w', encoding='utf-8',
                 newline='\n').write(wt)
        else:
            d = get(sess, {'action': 'parse', 'page': title, 'prop': 'text',
                           'format': 'json', 'formatversion': '2',
                           'disableeditsection': '1'})
            try:
                txt = HtmlText().feed(d['parse']['text'])
            except Exception:
                print('MISS %-16s %s' % (key, title))
                time.sleep(3)
                continue
            rid = revid(sess, title)
        if not txt or len(txt) < 80:
            print('EMPTY %-15s %s (%d)' % (key, title, len(txt or '')))
            time.sleep(3)
            continue
        open(os.path.join(OUT, key + '.txt'), 'w', encoding='utf-8',
             newline='\n').write(txt)
        manifest[key] = {
            'title': title, 'url': url, 'revid': rid,
            'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
            'chars': len(txt), 'edition': edition, 'evidence_tier': tier,
            'usable_for_quotes': usable, 'edition_note': note, 'method': mode,
        }
        print('%3d/%3d OK  %-16s %-34s %6d chars'
              % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8', newline='\n'),
                  ensure_ascii=False, indent=2)
        time.sleep(2.5)
    print('manifest keys', len(manifest))


if __name__ == '__main__':
    main()
