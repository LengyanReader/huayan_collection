# -*- coding: utf-8 -*-
"""Fetch Xunzi source texts from zh.wikisource.org.

Two acquisition modes:
  export  plain wikitext (白文、序跋、史傳)
  parse   rendered HTML (王先謙《荀子集解》各卷為 Page: 轉錄，須取渲染後文本)

Wikisource is a digital surrogate; the article cites the underlying editions
(楊倞注本、清光緒十七年王先謙集解刻本、四庫本 etc.) and records surrogate
URL, revid and access date in manifest.json.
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
UA = 'huayan_collection-xunzi-research/0.1 (low-rate manual research; contact: repo owner)'
API = 'https://zh.wikisource.org/w/api.php'

# key, title, mode, edition, tier, usable, note
PAGES = [
    # 白文三十二篇（楊倞注本經文，注文 {{*|…}} 一律刪去）
    ('xz_01_quanxue', '荀子/勸學篇', 'export', '楊倞注本《荀子》卷一（維基文庫錄文，注文已刪；底本未署）', 'B', True,
     '錄文與四部叢刊影宋本系統相近，然維基文庫未署底本，故不列 A。'),
    ('xz_02_xiushen', '荀子/修身篇', 'export', '楊倞注本《荀子》卷一（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_03_bugou', '荀子/不苟篇', 'export', '楊倞注本《荀子》卷二（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_04_rongru', '荀子/榮辱篇', 'export', '楊倞注本《荀子》卷二（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_05_feixiang', '荀子/非相篇', 'export', '楊倞注本《荀子》卷三（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_06_feishierzi', '荀子/非十二子篇', 'export', '楊倞注本《荀子》卷三（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_07_zhongni', '荀子/仲尼篇', 'export', '楊倞注本《荀子》卷三（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_08_chengxiang', '荀子/成相篇', 'export', '楊倞注本《荀子》卷四（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_09_ruxiao', '荀子/儒效篇', 'export', '楊倞注本《荀子》卷四（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_10_wangzhi', '荀子/王制篇', 'export', '楊倞注本《荀子》卷五（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_11_fuguo', '荀子/富國篇', 'export', '楊倞注本《荀子》卷六（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_12_wangba', '荀子/王霸篇', 'export', '楊倞注本《荀子》卷七（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_13_jundao', '荀子/君道篇', 'export', '楊倞注本《荀子》卷八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_14_chendao', '荀子/臣道篇', 'export', '楊倞注本《荀子》卷九（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_15_zhishi', '荀子/致士篇', 'export', '楊倞注本《荀子》卷九（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_16_yibing', '荀子/議兵篇', 'export', '楊倞注本《荀子》卷十（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_17_qiangguo', '荀子/彊國篇', 'export', '楊倞注本《荀子》卷十一（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_18_tianlun', '荀子/天論篇', 'export', '楊倞注本《荀子》卷十二（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_19_zhenglun', '荀子/正論篇', 'export', '楊倞注本《荀子》卷十三（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_20_yuelun', '荀子/樂論篇', 'export', '楊倞注本《荀子》卷十四（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_21_jiebi', '荀子/解蔽篇', 'export', '楊倞注本《荀子》卷十五（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_22_zhengming', '荀子/正名篇', 'export', '楊倞注本《荀子》卷十六（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_23_lilun', '荀子/禮論篇', 'export', '楊倞注本《荀子》卷十七（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_24_yousuo', '荀子/宥坐篇', 'export', '楊倞注本《荀子》卷十八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_25_zidao', '荀子/子道篇', 'export', '楊倞注本《荀子》卷十八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_26_xinge', '荀子/性惡篇', 'export', '楊倞注本《荀子》卷十八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_27_faxing', '荀子/法行篇', 'export', '楊倞注本《荀子》卷十八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_28_aigong', '荀子/哀公篇', 'export', '楊倞注本《荀子》卷十八（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_29_dalue', '荀子/大略篇', 'export', '楊倞注本《荀子》卷十九（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_30_yaowen', '荀子/堯問篇', 'export', '楊倞注本《荀子》卷二十（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_31_junzi', '荀子/君子篇', 'export', '楊倞注本《荀子》卷二十（錄文，注文已刪）', 'B', True, '同上。'),
    ('xz_32_fu', '荀子/賦篇', 'export', '楊倞注本《荀子》卷二十（錄文，注文已刪）', 'B', True, '同上。'),
    # 序跋與敘錄
    ('xz_yangxu', '荀子/荀子序', 'export', '楊倞《荀子序》（錄文，底本未署）', 'B', True, '楊倞注本卷首序。'),
    ('liuxiang_xulu', '荀卿新書十二卷三十二篇', 'export', '劉向《孫卿書錄》（錄文，底本未署）', 'B', True,
     '即《荀子集解》所附劉向敘錄之別本。'),
    # 王先謙《荀子集解》二十卷（Page: 轉錄，須取渲染文本）
    ('jj_00_xu', '荀子集解/序', 'parse', '清光緒十七年刻本《荀子集解》卷首序', 'B', True,
     '影本：IA 02091525.cn 等十冊（清光緒十七年刻本，北大藏 CADAL 掃描）。'),
    ('jj_00_yangxu', '荀子集解/楊倞序', 'parse', '清光緒十七年刻本《荀子集解》卷首楊倞序', 'B', True,
     '影本：IA 02091525.cn 等十冊。'),
    ('jj_00_lilue', '荀子集解/例略', 'parse', '清光緒十七年刻本《荀子集解》例略', 'B', True,
     '影本：IA 02091525.cn 等十冊。'),
    ('jj_00_liuxiang', '荀子集解/劉向敘錄', 'parse', '清光緒十七年刻本《荀子集解》所附劉向敘錄', 'B', True,
     '影本：IA 02091525.cn 等十冊。'),
    ('jj_00_xinmulu', '荀子集解/新目錄', 'parse', '清光緒十七年刻本《荀子集解》新目錄', 'B', True,
     '影本：IA 02091525.cn 等十冊。'),
    ('jj_00_kaozheng1', '荀子集解/攷證上', 'parse', '清光緒十七年刻本《荀子集解》攷證上', 'B', True,
     '影本：IA 02091524.cn《荀子考異》及 02091525.cn 等。'),
    ('jj_00_kaozheng2', '荀子集解/攷證下', 'parse', '清光緒十七年刻本《荀子集解》攷證下', 'B', True,
     '影本：IA 02091524.cn《荀子考異》及 02091525.cn 等。'),
    ('jj_01', '荀子集解/卷一', 'parse', '清光緒十七年刻本《荀子集解》卷一（勸學、修身）', 'B', True, '影本：IA 02091526.cn。'),
    ('jj_02', '荀子集解/卷二', 'parse', '清光緒十七年刻本《荀子集解》卷二（不苟、榮辱）', 'B', True, '影本：IA 02091526.cn。'),
    ('jj_03', '荀子集解/卷三', 'parse', '清光緒十七年刻本《荀子集解》卷三（非相、非十二子、仲尼）', 'B', True, '影本：IA 02091527.cn。'),
    ('jj_04', '荀子集解/卷四', 'parse', '清光緒十七年刻本《荀子集解》卷四（成相、儒效）', 'B', True, '影本：IA 02091527.cn。'),
    ('jj_05', '荀子集解/卷五', 'parse', '清光緒十七年刻本《荀子集解》卷五（王制）', 'B', True, '影本：IA 02091527.cn。'),
    ('jj_06', '荀子集解/卷六', 'parse', '清光緒十七年刻本《荀子集解》卷六（富國）', 'B', True, '影本：IA 02091528.cn。'),
    ('jj_07', '荀子集解/卷七', 'parse', '清光緒十七年刻本《荀子集解》卷七（王霸）', 'B', True, '影本：IA 02091528.cn。'),
    ('jj_08', '荀子集解/卷八', 'parse', '清光緒十七年刻本《荀子集解》卷八（君道）', 'B', True, '影本：IA 02091528.cn。'),
    ('jj_09', '荀子集解/卷九', 'parse', '清光緒十七年刻本《荀子集解》卷九（臣道、致士）', 'B', True, '影本：IA 02091529.cn。'),
    ('jj_10', '荀子集解/卷十', 'parse', '清光緒十七年刻本《荀子集解》卷十（議兵）', 'B', True, '影本：IA 02091529.cn。'),
    ('jj_11', '荀子集解/卷十一', 'parse', '清光緒十七年刻本《荀子集解》卷十一（彊國）', 'B', True, '影本：IA 02091529.cn。'),
    ('jj_12', '荀子集解/卷十二', 'parse', '清光緒十七年刻本《荀子集解》卷十二（天論）', 'B', True, '影本：IA 02091530.cn。'),
    ('jj_13', '荀子集解/卷十三', 'parse', '清光緒十七年刻本《荀子集解》卷十三（正論）', 'B', True, '影本：IA 02091530.cn。'),
    ('jj_14', '荀子集解/卷十四', 'parse', '清光緒十七年刻本《荀子集解》卷十四（樂論）', 'B', True, '影本：IA 02091530.cn。'),
    ('jj_15', '荀子集解/卷十五', 'parse', '清光緒十七年刻本《荀子集解》卷十五（解蔽）', 'B', True, '影本：IA 02091531.cn。'),
    ('jj_16', '荀子集解/卷十六', 'parse', '清光緒十七年刻本《荀子集解》卷十六（正名）', 'B', True, '影本：IA 02091531.cn。'),
    ('jj_17', '荀子集解/卷十七', 'parse', '清光緒十七年刻本《荀子集解》卷十七（禮論）', 'B', True, '影本：IA 02091531.cn。'),
    ('jj_18', '荀子集解/卷十八', 'parse', '清光緒十七年刻本《荀子集解》卷十八（宥坐、子道、性惡、法行、哀公）', 'B', True, '影本：IA 02091532.cn。'),
    ('jj_19', '荀子集解/卷十九', 'parse', '清光緒十七年刻本《荀子集解》卷十九（大略）', 'B', True, '影本：IA 02091532.cn。'),
    ('jj_20', '荀子集解/卷二十', 'parse', '清光緒十七年刻本《荀子集解》卷二十（堯問、君子、賦）', 'B', True, '影本：IA 02091533.cn。'),
    # 史傳與目錄
    ('shiji_074', '史記 (維基文庫點校本)/卷074', 'export', '《史記》卷七十四〈孟子荀卿列傳〉，中華書局點校本', 'B', True,
     '錄文底本為點校本；明刻本影印另存 IA，未逐葉對校。'),
    ('shiji_087', '史記 (維基文庫點校本)/卷087', 'export', '《史記》卷八十七〈李斯列傳〉，中華書局點校本', 'B', True,
     '錄文底本為點校本。'),
    ('hanshu_030', '漢書/卷030', 'export', '《漢書》卷三十〈藝文志〉', 'C', True, '通行錄文。'),
    ('zhanguoce_chu4', '戰國策 (士禮居叢書本)/楚/四', 'export', '《戰國策》卷十四〈楚策四〉，士禮居叢書本', 'B', True,
     '士禮居叢書本錄文；影本待核。'),
    ('yantielun_04', '鹽鐵論/卷04', 'export', '《鹽鐵論》卷四', 'C', True, '通行錄文。'),
    ('zhuzi_yulei_137', '朱子語類/137', 'export', '《朱子語類》卷一百三十七〈戰國漢唐諸子〉', 'C', True,
     '通行錄文；明刻本影印存於 IA，未逐葉對校。'),
    ('siku_091', '欽定四庫全書總目 (浙本)/卷091', 'export', '《欽定四庫全書總目》卷九十一〈子部・儒家類〉', 'B', True,
     '浙本錄文。'),
    # 接受史
    ('hanyu_duxun', '讀荀', 'export', '韓愈〈讀荀〉（錄文，底本未署）', 'C', True, '通行錄文。'),
    ('sushi_xunqinglun', '荀卿論', 'export', '蘇軾〈荀卿論〉（錄文，底本未署）', 'C', True, '通行錄文。'),
    ('bianxunzi', '辨荀子', 'export', '〈辨荀子〉（錄文，撰者待核）', 'C', True, '通行錄文；撰者與出處待核。'),
    ('du_xunzi_shuhou', '讀荀子書後', 'export', '〈讀荀子書後〉（錄文，撰者待核）', 'C', True,
     '通行錄文；撰者與出處待核。'),
    ('shuxue', '述學', 'export', '汪中《述學》（錄文，底本未署）', 'C', True,
     '通行錄文；其中〈荀卿子通論〉一節待定位。'),
]

DROP_NAMED = {
    'SK notes', 'SKchar', 'SKQS header', 'SKQS', 'Header', 'Header2', 'header', 'header2',
    'versions', 'PD-old', 'YL', 'wikipedia', 'wikisource', 'commons', '專用',
    'Inuse', 'inuse', '四部叢刊頁眉', 'footer',
}


def clean_wikitext(wt):
    """Wikitext -> plain text; for 荀子白文 pages drop 楊倞注 {{*|…}} first."""
    t = wt
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'\{\{\*\|.*?\}\}', '', t, flags=re.S)   # 楊倞注
    t = re.sub(r'-\{(?:H|T)\|[^}]*\}-', '', t)
    t = re.sub(r'-\{([^{}|]*)\}-', r'\1', t)

    def _tmpl(m):
        body = m.group(1)
        if '\n' in body:
            return ''
        name, sep, rest = body.partition('|')
        name = name.strip()
        if name in DROP_NAMED:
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
    t = re.sub(r'〔\d+〕', '', t)
    t = re.sub(r'#\d+', '', t)
    t = t.replace('&nbsp;', ' ')
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()


class HtmlText:
    """Minimal HTML -> text with block breaks."""
    SKIP = {'script', 'style', 'sup'}
    BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5', 'table'}

    def __init__(self):
        from html.parser import HTMLParser

        class _P(HTMLParser):
            SKIP = {'script', 'style', 'sup'}
            BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5',
                     'table', 'dl', 'dt', 'dd'}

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
        self._p.feed(html)
        t = ''.join(self._p.out)
        t = re.sub(r'[ \t\u00a0]+', ' ', t)
        t = re.sub(r'\n{3,}', '\n\n', t)
        return t.strip()


def get(sess, params, tries=5):
    for attempt in range(tries):
        try:
            r = sess.get(API, params=params, timeout=180)
            if r.status_code == 200:
                return r.json()
            print('    status', r.status_code)
        except Exception as e:
            print('    err', repr(e)[:100])
        time.sleep(10 * (attempt + 1))
    return None


def revid(sess, title):
    d = get(sess, {'action': 'query', 'prop': 'revisions', 'titles': title,
                   'rvprop': 'ids|timestamp', 'format': 'json', 'formatversion': '2'})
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

    todo = [p for p in PAGES if p[0] not in manifest]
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
                print('MISS %-18s %s' % (key, title))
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
                print('MISS %-18s %s' % (key, title))
                time.sleep(3)
                continue
            rid = revid(sess, title)
        if not txt or len(txt) < 80:
            print('EMPTY %-17s %s (%d)' % (key, title, len(txt or '')))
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
        print('%3d/%3d OK  %-18s %-30s %6d chars' % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(2.5)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
