# -*- coding: utf-8 -*-
"""Fetch Dong Zhongshu source texts from zh.wikisource.org.

Modes:
  export  plain wikitext (漢書、史記、點校本、論衡、目錄)
  parse   rendered HTML (四庫全書本／四部叢刊本《春秋繁露》、總目、崇文總目)

定本：文淵閣《四庫全書》本《春秋繁露》十七卷。
對校：四部叢刊景武英殿聚珍本《春秋繁露》十七卷。
句讀：維基文庫點校本《春秋繁露》（底本未署，只作斷句與對校）。
"""
import datetime
import json
import os
import re
import sys
import time

from ws import get, session

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')

DROP_NAMED = {'Header', 'header', 'SKQS header', 'SKQS footer', 'PD-old',
              '檢索', 'reflist', '四部叢刊頁眉', 'SK list', 'Other versions',
              'versions', 'Textquality'}

CN = ['一', '二', '三', '四', '五', '六', '七', '八', '九', '十',
      '十一', '十二', '十三', '十四', '十五', '十六', '十七']

PAGES = []
for i in range(1, 18):
    PAGES.append(('fL_%02d' % i, '春秋繁露 (四庫全書本)/卷%02d' % i, 'parse',
                  '文淵閣《四庫全書》本《春秋繁露》卷%s（維基文庫據影印本轉錄）' % CN[i - 1],
                  'B', True, '四庫本轉錄；未與影本逐葉目驗，故不列 A。'))
PAGES.append(('fL_front', '春秋繁露 (四庫全書本)/目録', 'parse',
              '文淵閣《四庫全書》本《春秋繁露》目録', 'B', True,
              '八十二篇篇目與卷次。'))
for i in range(1, 18):
    PAGES.append(('fS_%02d' % i, '春秋繁露 (四部叢刊本)/卷%s' % ('第' + CN[i - 1] if i < 11 else '第' + CN[i - 1]),
                  'parse',
                  '《四部叢刊》景上海涵芬樓藏武英殿聚珍版本《春秋繁露》卷%s' % CN[i - 1],
                  'B', True, '武英殿聚珍本；與四庫本對校。'))
PAGES.append(('fS_front', '春秋繁露 (四部叢刊本)/目録', 'parse',
              '《四部叢刊》本《春秋繁露》目録', 'B', True, ''))
for i in range(1, 18):
    PAGES.append(('fD_%02d' % i, '春秋繁露 (維基文庫點校本)/卷%02d' % i, 'export',
                  '維基文庫《春秋繁露》點校本卷%s（底本未署，標點為維基文庫用戶所加）' % CN[i - 1],
                  'C', True, '通行錄文，作句讀與對校；不用以改定四庫本字面。'))

PAGES += [
    ('hs_056', '漢書/卷056', 'export', '《漢書》卷五十六·董仲舒傳（維基文庫錄文，注為顏師古）', 'B', True,
     '正文為班固書；顏師古注已刪，不入引文。'),
    ('hs_027', '漢書/卷027', 'export', '《漢書》卷二十七·五行志（維基文庫錄文）', 'B', True,
     '董仲舒災異說多見此志；注已刪。'),
    ('hs_024', '漢書/卷024', 'export', '《漢書》卷二十四·食貨志（維基文庫錄文）', 'B', True,
     '限民名田、去奴婢之議見此。'),
    ('hs_030', '漢書/卷030', 'export', '《漢書》卷三十·藝文志', 'B', True,
     '六藝略春秋類著錄董仲舒百二十三篇、公羊治獄十六篇。'),
    ('hs_022', '漢書/卷022', 'export', '《漢書》卷二十二·禮樂志', 'B', True, ''),
    ('hs_006', '漢書/卷006', 'export', '《漢書》卷六·武帝紀', 'B', True,
     '「罷黜百家」語見卷末贊。'),
    ('hs_088', '漢書/卷088', 'export', '《漢書》卷八十八·儒林傳', 'B', True, ''),
    ('hs_075', '漢書/卷075', 'export', '《漢書》卷七十五·眭兩夏侯京翼李傳', 'B', True,
     '西漢災異學後學；用以說明董氏災異說的流變。'),
    ('sj_121', '史記 (維基文庫點校本)/卷121', 'export',
     '《史記》卷一百二十一·儒林列傳（維基文庫點校本）', 'B', True, ''),
    ('lunheng_03', '論衡/03', 'export', '王充《論衡》卷三·本性（維基文庫錄文）', 'B', True,
     '王充論性諸家，含董仲舒。'),
    ('zhuzi_137', '朱子語類/137', 'export', '《朱子語類》卷一百三十七·戰國漢唐諸子', 'B', True, ''),
    ('junzhai_01', '郡齋讀書志/卷一', 'export', '晁公武《郡齋讀書志》卷一·春秋類', 'B', True, ''),
    ('zhizhai_03', '直齋書錄解題/卷三', 'export', '陳振孫《直齋書錄解題》卷三·春秋類', 'B', True, ''),
    ('wentxian_183', '文獻通考/卷一百八十三', 'export', '馬端臨《文獻通考》卷一百八十三·經籍考十（春秋）', 'B', True, ''),
    ('siku_029', '欽定四庫全書總目 (浙本)/卷029', 'parse',
     '《欽定四庫全書總目》卷二十九·經部二十九·春秋類四（浙本）', 'B', True,
     '含《春秋繁露》提要。'),
    ('chongwen_02', '崇文總目 (四庫全書本)/卷02', 'parse',
     '《崇文總目》卷二（四庫全書本）', 'B', True,
     '北宋著錄，四庫提要謂其疑《繁露》。'),
    ('suishu_032', '隋書/卷32', 'export', '《隋書》卷三十二·經籍志一（春秋類）', 'B', True,
     '春秋決事十卷、春秋繁露十七卷之著錄。'),
    ('lunheng_13', '論衡/13', 'export', '王充《論衡》本性篇第十三（維基文庫錄文）', 'C', True,
     '通行錄文；王充引董仲舒情性說並駁之。'),
    ('lunheng_43', '論衡/43', 'export', '王充《論衡》變動篇第四十三（維基文庫錄文）', 'C', True,
     '通行錄文；王充駁災異譴告、天人感應。'),
    ('taiping_640', '太平御覽 (四庫全書本)/卷0640', 'parse',
     '《太平御覽》卷六百四十·刑法部·決獄（四庫全書本）', 'B', True,
     '存董仲舒春秋決獄二事。'),
    ('jingyikao_171', '經義考 (四庫全書本)/卷171', 'parse',
     '朱彝尊《經義考》卷一百七十一·春秋（四庫全書本）', 'B', True,
     '春秋繁露、春秋決事條，錄歐陽修、黃震、程端學、王鏊諸說。'),
    ('yuke_01', '野客叢書/卷01', 'export', '王楙《野客叢書》卷一·董仲舒決獄事', 'B', True,
     '轉引東晉于氏表所舉決獄二事。'),
    ('yuhai_040', '玉海 (四庫全書本)/卷040', 'parse',
     '王應麟《玉海》卷四十·藝文·春秋（四庫全書本）', 'B', True,
     '漢志、隋志、唐志著錄及應劭、鹽鐵論語。'),
    ('hs_023', '漢書/卷023', 'export', '《漢書》卷二十三·刑法志', 'B', True, ''),
]

DROP_LINE = re.compile(r'^\s*(←|→|卷[一二三四五六七八九十]+|春秋繁露|'
                       r'董仲舒傳|五行志|食貨志|藝文志|禮樂志|武帝紀|儒林傳)\s*$')


def clean_wikitext(wt):
    t = wt
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'<ref[^>]*/>', '', t)
    t = re.sub(r'\{\{gap\}\}', '', t)
    t = re.sub(r'\{\{\*\|[^{}]*\}\}', '', t)      # 顏師古注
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

    for _ in range(6):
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
    sess = session()

    todo = [p for p in PAGES if p[0] not in manifest]
    print('todo:', len(todo))
    for n, (key, title, mode, edition, tier, usable, note) in enumerate(todo, 1):
        url = 'https://zh.wikisource.org/wiki/' + \
              __import__('requests').utils.quote(title.replace(' ', '_'))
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
                print('MISS %-14s %s' % (key, title))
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
                print('MISS %-14s %s' % (key, title))
                time.sleep(3)
                continue
            rid = revid(sess, title)
        if not txt or len(txt) < 80:
            print('EMPTY %-13s %s (%d)' % (key, title, len(txt or '')))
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
        print('%3d/%3d OK  %-13s %-40s %6d chars' % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(2.5)
    print('done. manifest keys:', len(manifest))


if __name__ == '__main__':
    main()
