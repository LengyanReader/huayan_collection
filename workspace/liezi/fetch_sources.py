# -*- coding: utf-8 -*-
"""Fetch Liezi source texts from zh.wikisource.org.

Modes:
  export  plain wikitext (白文、史志、序跋、批評)
  parse   rendered HTML (四庫全書本《列子》、四庫總目卷146 為 Page: 轉錄)

The 四庫本 is used as the 定本 for verse quotes; the 白文 pages serve as
cross-checks.  All snapshots record surrogate URL, revid and access date.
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
UA = 'huayan_collection-liezi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

DROP_NAMED = {'Header', 'header', 'SKQS header', 'SKQS footer', 'PD-old',
              '檢索', '四子真經', '先秦作品', 'wwc', 'reflist'}

# key, title, mode, edition, tier, usable, note
PAGES = [
    # 四庫全書本（張湛注、殷敬順釋文），用作定本
    ('skqs_01', '列子 (四庫全書本)/卷1', 'parse',
     '文淵閣《四庫全書》本《列子》卷一（維基文庫據影印本轉錄，張湛注、殷敬順釋文）', 'B', True,
     '四庫本轉錄；未與影本逐葉目驗，故不列 A。'),
    ('skqs_02', '列子 (四庫全書本)/卷2', 'parse',
     '文淵閣《四庫全書》本《列子》卷二（同上）', 'B', True, '同上。'),
    ('skqs_03', '列子 (四庫全書本)/卷3', 'parse',
     '文淵閣《四庫全書》本《列子》卷三（同上）', 'B', True, '同上。'),
    ('skqs_04', '列子 (四庫全書本)/卷4', 'parse',
     '文淵閣《四庫全書》本《列子》卷四（同上）', 'B', True, '同上。'),
    ('skqs_05', '列子 (四庫全書本)/卷5', 'parse',
     '文淵閣《四庫全書》本《列子》卷五（同上）', 'B', True, '同上。'),
    ('skqs_06', '列子 (四庫全書本)/卷6', 'parse',
     '文淵閣《四庫全書》本《列子》卷六（同上）', 'B', True, '同上。'),
    ('skqs_07', '列子 (四庫全書本)/卷7', 'parse',
     '文淵閣《四庫全書》本《列子》卷七（同上）', 'B', True, '同上。'),
    ('skqs_08', '列子 (四庫全書本)/卷8', 'parse',
     '文淵閣《四庫全書》本《列子》卷八（同上）', 'B', True, '同上。'),
    # 白文八篇（通行錄文，作對校）
    ('lz_01_tianrui', '列子/天瑞篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True,
     '通行錄文，與四庫本對校；異文各照底本。'),
    ('lz_02_huangdi', '列子/黃帝篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_03_zhoumuwang', '列子/周穆王篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_04_zhongni', '列子/仲尼篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_05_tangwen', '列子/湯問篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_06_liming', '列子/力命篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_07_yangzhu', '列子/楊朱篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    ('lz_08_shuofu', '列子/說符篇', 'export',
     '維基文庫《列子》白文（通行錄文，未署底本）', 'C', True, '同上。'),
    # 序錄與附錄
    ('jishi_fu2', '列子集釋/附2', 'export',
     '楊伯峻《列子集釋》附錄二「重要序論匯錄」（中華書局本；含劉向目錄、張湛序等）', 'B', True,
     '只取附錄所收古籍原文；楊氏案語不入引文。'),
    ('jishi_fu1', '列子集釋/附1', 'export',
     '楊伯峻《列子集釋》附錄一「張湛事跡輯略」', 'B', True,
     '輯略所引《世說新語》注、《晉書》等原文可引；楊氏案語不入引文。'),
    ('siku_146', '欽定四庫全書總目 (四庫全書本)/子部/卷146', 'parse',
     '《欽定四庫全書總目》卷一百四十六·子部五十六·道家類（文淵閣本轉錄）', 'B', True,
     '含《列子》提要；Page: 轉錄，取渲染文本。'),
    # 四庫本卷首：提要、張湛序、劉向目錄
    ('siku_front', '列子 (四庫全書本)', 'parse',
     '文淵閣《四庫全書》本《列子》卷首（提要、張湛注原序、劉向目錄原序，維基文庫據影印本轉錄）',
     'B', True, '四庫本卷首；注文與小字夾註已刪。'),
    # 史志
    ('hanshu_030', '漢書/卷030', 'export', '《漢書》卷三十·藝文志', 'B', True, ''),
    ('suishu_034', '隋書/卷34', 'export', '《隋書》卷三十四·經籍志三', 'B', True, ''),
    ('jiutangshu_046', '舊唐書/卷46', 'export', '《舊唐書》卷四十六·經籍志上', 'B', True, ''),
    ('xintangshu_059', '新唐書/卷059', 'export', '《新唐書》卷五十九·藝文志三', 'B', True, ''),
    ('songshi_205', '宋史/卷205', 'export', '《宋史》卷二百五·藝文志四', 'B', True, ''),
    # 封號
    ('tanghuiyao_050', '唐會要/卷050', 'export', '《唐會要》卷五十·尊崇道教', 'B', True, ''),
    ('tianbao_zou', '議加文列庚桑為真人奏（天寶元年三月中書門下）', 'export',
     '《全唐文》所收天寶元年三月中書門下奏（維基文庫錄文）', 'B', True,
     '原奏；據以說明列子封沖虛真人之年。'),
    ('songshi_007', '宋史/卷007', 'export', '《宋史》卷七·真宗紀二', 'B', True, ''),
    # 批評史與目錄
    ('bian_liezi', '辯列子', 'export', '柳宗元《辯列子》（《柳河東集》卷四）', 'B', True, ''),
    ('zuilu_liezi', '最錄列子', 'export', '龔自珍《最錄列子》（《龔定盦全集》）', 'B', True, ''),
    ('zilue_01', '子略/卷一', 'export', '高似孫《子略》卷一', 'B', True, ''),
    ('junzhai_11', '郡齋讀書志/卷十一', 'export', '晁公武《郡齋讀書志》卷十一·道家類', 'B', True, ''),
    ('zhizhai_09', '直齋書錄解題/卷九', 'export', '陳振孫《直齋書錄解題》卷九·道家類', 'B', True, ''),
    ('wenxian_211', '文獻通考/卷二百十一', 'export', '馬端臨《文獻通考》卷二百十一·經籍考', 'B', True, ''),
    ('zhuzi_125', '朱子語類/125', 'export', '《朱子語類》卷一百二十五·老莊列', 'B', True, ''),
    ('shijia_18', '十駕齋養新錄/卷十八', 'export', '錢大昕《十駕齋養新錄》卷十八', 'B', True, ''),
    ('gujinweishu', '古今偽書考', 'export', '姚際恆《古今偽書考》（總目）', 'C', True,
     '所列《列子》條在分頁，總目僅存書名，故作線索。'),
    ('shizi_01', '尸子/卷上', 'export', '《尸子》卷上（通行輯本）', 'C', True,
     '通行輯本，非先秦原帙；「列子貴虛」一語據此。'),
]

DROP_LINE = re.compile(r'^\s*(←|→|卷[一二三四五六七八九十]+|列子集釋|'
                       r'張湛事跡輯略|重要序論匯錄)\s*$'
                       r'|^\s*(?:←|→)\s*卷[一二三四五六七八九十]+\s*$')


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
    t = re.sub(r'〔\d+〕', '', t)
    t = re.sub(r'#\d+', '', t)
    t = t.replace('&nbsp;', ' ')
    lines = [l.strip() for l in t.split('\n')]
    lines = [l for l in lines if l and not DROP_LINE.match(l)]
    t = '\n\n'.join(lines)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()


class HtmlText:
    SKIP = {'script', 'style', 'sup', 'small'}
    BLOCK = {'p', 'div', 'br', 'li', 'tr', 'h1', 'h2', 'h3', 'h4', 'h5',
             'table', 'dl', 'dt', 'dd'}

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
                    # SKchar templates render rare glyphs as images whose alt
                    # attribute carries the character itself.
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
        print('%3d/%3d OK  %-18s %-34s %6d chars' % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(2.5)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
