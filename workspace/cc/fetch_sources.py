# -*- coding: utf-8 -*-
"""Fetch Chen Tuan source texts from zh.wikisource.org (via local proxy).

Every snapshot records surrogate URL, revid, access date, edition and tier.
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
UA = 'huayan_collection-cc-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

DROP_NAMED = {'Header', 'header', 'SKQS header', 'SKQS footer', 'PD-old',
              '檢索', 'reflist', 'Reflist'}
DROP_LINE = re.compile(r'^(<noinclude>|</noinclude>|__\w+__|\[\[Category:.*\]\])$')

PAGES = [
    # 正史・编年
    ('songshi_457', '宋史/卷457', 'export',
     '《宋史》卷四百五十七〈隱逸上〉（武英殿本；維基文庫錄文）', 'B', True,
     '陳摶傳在此卷。'),
    ('songshi_427', '宋史/卷427', 'export',
     '《宋史》卷四百二十七〈道學一〉（武英殿本；維基文庫錄文）', 'B', True,
     '邵雍、周敦頤等，圖書易學背景。'),
    ('songshi_428', '宋史/卷428', 'export',
     '《宋史》卷四百二十八〈道學二〉（武英殿本；維基文庫錄文）', 'B', True,
     '程氏門人，張載等。'),
    ('songshi_206', '宋史/卷206', 'export',
     '《宋史》卷二百六〈藝文志五〉（武英殿本；維基文庫錄文）', 'B', True,
     '著錄陳摶諸書。'),
    ('dongdu_118', '東都事略/卷118', 'export',
     '宋王稱《東都事略》卷一百十八〈隱逸傳〉（適園叢書本；維基文庫錄文）', 'B', True,
     '陳摶附見。'),
    ('xuzizhi_9', '續資治通鑑長編/卷009', 'export',
     '宋李燾《續資治通鑑長編》卷九（浙江書局本；維基文庫錄文）', 'B', True,
     '太祖朝，陳摶入朝事。'),
    # 道藏・道門傳記
    ('taihua', '太華希夷志', 'export',
     '元張輅《太華希夷志》二卷（正統道藏本；維基文庫錄文）', 'B', True,
     '道門傳記，多仙話，須與史傳分層。'),
    ('yinzhenjun', '陰真君還丹歌註', 'export',
     '《陰真君還丹歌註》（正統道藏本；維基文庫錄文）', 'B', True,
     '舊題陳摶註，丹法文本。'),
    ('zhengyi', '正易心法', 'export',
     '《正易心法》（維基文庫錄文）', 'B', True,
     '舊題麻衣道者撰、陳摶註；真偽有爭。'),
    # 宋元学案・易学背景
    ('songyuan_009', '宋元學案/卷009', 'export',
     '清黃宗羲等《宋元學案》卷九〈百源學案上〉（通行錄文）', 'B', True,
     '邵雍一派，述陳摶傳圖之說。'),
    # 宋人笔记
    ('yuhu', '玉壺清話', 'export',
     '宋文瑩《玉壺清話》（通行錄文；維基文庫合卷本）', 'B', True,
     '多條陳摶逸事。'),
    ('guier', '貴耳集', 'export',
     '宋張端義《貴耳集》（通行錄文；維基文庫合卷本）', 'B', True,
     '含陳摶條。'),
    ('xiangshan_s', '湘山野錄/卷上', 'export',
     '宋文瑩《湘山野錄》卷上（通行錄文）', 'B', True, ''),
    ('xiangshan_m', '湘山野錄/卷中', 'export',
     '宋文瑩《湘山野錄》卷中（通行錄文）', 'B', True, ''),
    ('xiangshan_x', '湘山野錄/卷下', 'export',
     '宋文瑩《湘山野錄》卷下（通行錄文）', 'B', True, ''),
    ('mianshui_4', '澠水燕談錄/卷四', 'export',
     '宋王闢之《澠水燕談錄》卷四（通行錄文）', 'B', True, ''),
    ('qingxiang_1', '青箱雜記/卷一', 'export',
     '宋吳處厚《青箱雜記》卷一（通行錄文）', 'B', True, ''),
    ('qingxiang_2', '青箱雜記/卷二', 'export',
     '宋吳處厚《青箱雜記》卷二（通行錄文）', 'B', True, ''),
    ('shaoshi_1', '邵氏聞見錄/卷一', 'export',
     '宋邵伯溫《邵氏聞見錄》卷一（通行錄文）', 'B', True, ''),
    ('qidong_1', '齊東野語/卷一', 'export',
     '宋周密《齊東野語》卷一（通行錄文）', 'B', True, ''),
    ('laoxuean_1', '老學庵筆記/卷一', 'export',
     '宋陸游《老學庵筆記》卷一（通行錄文）', 'B', True, ''),
    ('nengai_1', '能改齋漫錄/卷一', 'export',
     '宋吳曾《能改齋漫錄》卷一（通行錄文）', 'B', True, ''),
    ('dongpo_1', '東坡志林/卷一', 'export',
     '宋蘇軾《東坡志林》卷一（通行錄文）', 'B', True, ''),
    ('wudaishibu', '五代史補', 'export',
     '宋陶岳《五代史補》（通行錄文）', 'B', True, ''),
    ('zunsheng', '遵生八牋', 'export',
     '明高濂《遵生八牋》（通行錄文）', 'B', True,
     '載陳希夷坐功圖一類導引材料，待核。'),
    # 傳授譜系（第二輪補探）
    ('songshi_435', '宋史/卷435', 'export',
     '《宋史》卷四百三十五〈儒林五〉朱震傳（武英殿本；維基文庫錄文）', 'B', True,
     '載陳摶→种放→穆修→李之才→邵雍之圖書傳授譜系，最關鍵之宋代文獻。'),
    ('songshi_431', '宋史/卷431', 'export',
     '《宋史》卷四百三十一〈儒林一〉（武英殿本；維基文庫錄文）', 'B', True,
     '李之才等。'),
    ('songshi_442', '宋史/卷442', 'export',
     '《宋史》卷四百四十二〈文苑四〉（武英殿本；維基文庫錄文）', 'B', True,
     '穆修等。'),
    ('songshi_459', '宋史/卷459', 'export',
     '《宋史》卷四百五十九〈隱逸下〉（武英殿本；維基文庫錄文）', 'B', True,
     '种放等，參陳摶門人。'),
    ('shaoshi_7', '邵氏聞見錄/卷七', 'export',
     '宋邵伯溫《邵氏聞見錄》卷七（通行錄文）', 'B', True,
     '邵雍家世與陳摶遺事。'),
    ('taijitushuo', '太極圖說', 'export',
     '宋周敦頤《太極圖說》（通行錄文）', 'B', True,
     '無極圖批判之所繫。'),
    ('tongshu', '通書', 'export',
     '宋周敦頤《通書》（通行錄文）', 'B', True, ''),
    ('junzhai', '郡齋讀書志', 'export',
     '宋晁公武《郡齋讀書志》（通行錄文）', 'B', True,
     '著錄陳摶書。'),
    ('zhizhai', '直齋書錄解題', 'export',
     '宋陳振孫《直齋書錄解題》（通行錄文）', 'B', True,
     '著錄陳摶書。'),
    ('songshi_202', '宋史/卷202', 'export',
     '《宋史》卷二百二〈藝文志一〉易類（武英殿本；維基文庫錄文）', 'B', True,
     '易類著錄，檢查陳摶《易龍圖》有無。'),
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
        print('%3d/%3d OK  %-16s %-34s %6d chars' % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8', newline='\n'),
                  ensure_ascii=False, indent=2)
        time.sleep(2.5)
    print('manifest keys', len(manifest))


if __name__ == '__main__':
    main()
