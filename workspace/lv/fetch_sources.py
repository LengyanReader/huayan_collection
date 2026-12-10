# -*- coding: utf-8 -*-
"""Fetch Lü Dongbin source texts from zh.wikisource.org.

Modes:
  export  plain wikitext (hagiography, Daoist scriptures, notes, drama)
  parse   rendered HTML (四庫總目 浙本, if needed)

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
UA = 'huayan_collection-lv-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

DROP_NAMED = {'Header', 'header', 'SKQS header', 'SKQS footer', 'PD-old',
              '檢索', 'reflist', 'Reflist'}

# key, title, mode, edition, tier, usable, note
PAGES = [
    # 明代《呂祖志》六卷（萬曆二十一年張國祥輯刻）
    ('lvz_01', '呂祖志/卷一', 'export',
     '《呂祖志》卷一（萬曆二十一年張國祥輯刻本；維基文庫錄文）', 'B', True,
     '含〈真人本傳〉、〈事績志〉；未與影本逐葉目驗，故不列 A。'),
    ('lvz_02', '呂祖志/卷二', 'export', '《呂祖志》卷二（同上）', 'B', True, '神通變化二十二條。'),
    ('lvz_03', '呂祖志/卷三', 'export', '《呂祖志》卷三（同上）', 'B', True, '經遊寺觀十條。'),
    ('lvz_04', '呂祖志/卷四', 'export', '《呂祖志》卷四（同上）', 'B', True, '詩。'),
    ('lvz_05', '呂祖志/卷五', 'export', '《呂祖志》卷五（同上）', 'B', True, '詩餘。'),
    ('lvz_06', '呂祖志/卷六', 'export', '《呂祖志》卷六（同上）', 'B', True, '道情、雜曲。'),
    # 元代苗善時《純陽帝君神化妙通紀》
    ('shenhua', '純陽帝君神化妙通紀', 'export',
     '元苗善時《純陽帝君神化妙通紀》（正統道藏本；維基文庫錄文）', 'B', True,
     '一百二十化，今存六卷；錄文恐非全帙，引文只取所見者。'),
    # 元《歷世真仙體道通鑑》卷四十五
    ('lishidai_45', '歷世真仙體道通鑑/45', 'export',
     '元趙道一《歷世真仙體道通鑑》卷四十五（正統道藏本）', 'B', True, '呂嵒傳。'),
    # 全真史料
    ('jinlian_01', '金蓮正宗記/卷一', 'export',
     '元樗櫟道人《金蓮正宗記》卷一（正統道藏本）', 'B', True, '東華帝君、正陽子、純陽子諸傳。'),
    ('xianyuan', '金蓮正宗仙源像傳', 'export',
     '元《金蓮正宗仙源像傳》（正統道藏本）', 'B', True,
     '含至元六年、至大三年贈封制詞，為封號第一手錄文。'),
    # 詩集
    ('huncheng', '純陽真人渾成集', 'export',
     '《純陽真人渾成集》（正統道藏本；殷誠安點校錄文）', 'B', True,
     '點校錄文，非影本；卷帙與道藏本對讀時須留意。'),
    ('benzhuan', '呂祖本傳', 'export',
     '《呂祖本傳》（清刻本錄文，維基文庫）', 'C', True, '晚出轉錄，作線索。'),
    ('nianpu', '呂祖年譜海山奇遇', 'export',
     '清《呂祖年譜海山奇遇》（空青洞天板；維基文庫錄文）', 'C', True,
     '清代扶鸞降筆系統，作信仰史材料，不作史實。'),
    ('xiaojing', '呂祖心經', 'export', '《呂祖心經》（通行錄文）', 'C', True, '通行錄文，未署底本。'),
    ('baoqao', '呂祖寶誥', 'export', '《呂祖寶誥》（通行錄文）', 'C', True, '通行錄文，未署底本。'),
    # 內丹
    ('zhonglv', '鍾呂傳道集', 'export',
     '《鍾呂傳道集》（正統道藏本；施肩吾傳）', 'B', True, '鍾離權述、呂岩集。'),
    ('lingbao', '秘傳正陽真人靈寶畢法', 'export',
     '《秘傳正陽真人靈寶畢法》三卷（正統道藏本；維基文庫錄文）', 'B', True,
     '題鍾離權著、呂嵒傳；錄文含直解，引文只取經文。'),
    ('jinhua', '太乙金華宗旨', 'export',
     '《太乙金華宗旨》（道藏輯要本；維基文庫錄文）', 'B', True,
     '清代扶鸞所出，託名呂祖；作文本層累材料。'),
    ('shangyang', '上陽子金丹大要仙派', 'export',
     '元陳致虛《上陽子金丹大要仙派》（正統道藏本）', 'B', True, '鍾呂以下仙派。'),
    ('jiji', '純陽演正孚佑帝君既濟真經', 'export',
     '《純陽演正孚佑帝君既濟真經》（通行錄文）', 'C', True, '通行錄文，未署底本。'),
    ('xingxin', '孚佑帝君醒心真經', 'export',
     '《孚佑帝君醒心真經》（通行錄文）', 'C', True, '通行錄文，未署底本。'),
    # 史傳、筆記、方志
    ('nenggai_18', '能改齋漫錄/卷十八', 'export',
     '宋吳曾《能改齋漫錄》卷十八（通行本）', 'B', True, '呂洞賓事。'),
    ('songshi_457', '宋史/卷457', 'export', '《宋史》卷四百五十七·隱逸傳', 'B', True, ''),
    ('yizhi_12', '夷堅志/志補12', 'export',
     '宋洪邁《夷堅志》志補卷十二（涵芬樓本；維基文庫錄文）', 'B', True, '呂翁諸條。'),
    ('yizhi_d18', '夷堅志/丁卷18', 'export',
     '宋洪邁《夷堅志》丁卷十八（同上）', 'B', True, '〈沁園春〉詞條。'),
    ('yueyang', '岳陽風土記', 'export', '宋范致明《岳陽風土記》（四庫本）', 'B', True, '岳陽樓、仙人跡。'),
    ('quantang_858', '全唐詩/卷858', 'export',
     '《全唐詩》卷八百五十八（清編《全唐詩》本）', 'B', True, '呂岩詩四十八首。'),
    ('siku_147', '欽定四庫全書總目 (浙本)/卷147', 'parse',
     '《欽定四庫全書總目》卷一百四十七·子部五十七·道家類存目（浙本）', 'B', True,
     '含《金丹詩訣》提要，辨呂岩詩之依託。'),
    # 碑刻
    ('beisong', '大朝重建大純陽萬壽宮之碑', 'export',
     '元《大朝重建大純陽萬壽宮之碑》（永樂宮碑；維基文庫錄文）', 'B', True,
     '碑在永樂宮；錄文未與原石目驗。'),
    # 戲曲小說
    ('handan_01', '邯鄲記/01', 'export', '明湯顯祖《邯鄲記》第一齣（通行本）', 'C', True,
     '戲曲文本，作接受史材料。'),
    ('handan_03', '邯鄲記/03', 'export', '明湯顯祖《邯鄲記》第三齣〈度世〉', 'C', True, '同上。'),
    ('huangliang', '邯鄲道省悟黃粱夢', 'export',
     '元馬致遠《邯鄲道省悟黃粱夢》雜劇（通行本）', 'C', True, '同上。'),
    ('yueyanglou', '呂洞賓三醉岳陽樓', 'export',
     '元馬致遠《呂洞賓三醉岳陽樓》雜劇（通行本）', 'C', True, '同上。'),
    ('xingshi_22', '醒世恆言/第22卷', 'export',
     '明馮夢龍《醒世恆言》第二十二卷〈呂洞賓飛劍斬黃龍〉', 'C', True, '同上。'),
    ('feijian_01', '飛劍記/01', 'export',
     '明鄧志謨《飛劍記》第一回（通行本）', 'C', True, '神魔小說，作接受史材料。'),
    # 清代《呂祖全書》三十二卷本
    ('quanshu_xu', '呂祖全書 (32卷本)/序', 'export',
     '清《呂祖全書》三十二卷本卷首序（維基文庫錄文）', 'B', True,
     '乾隆間邵志琳增輯本；序跋為扶乩信仰史材料。'),
    ('quanshu_fanli', '呂祖全書 (32卷本)/凡例', 'export',
     '清《呂祖全書》三十二卷本〈凡例〉', 'B', True, '同上。'),
    ('quanshu_01', '呂祖全書 (32卷本)/卷一', 'export',
     '清《呂祖全書》三十二卷本卷一（本傳、事蹟）', 'B', True, '同上。'),
    ('quanshu_29', '呂祖全書 (32卷本)/卷二十九', 'export',
     '清《呂祖全書》三十二卷本卷二十九', 'B', True, '同上。'),
    ('quanshu_32', '呂祖全書 (32卷本)/卷三十二', 'export',
     '清《呂祖全書》三十二卷本卷三十二（誥、讚）', 'B', True, '同上。'),
]

DROP_LINE = re.compile(r'^\s*(←|→|卷[一二三四五六七八九十]+|呂祖志|呂祖全書)\s*$')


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
        print('%3d/%3d OK  %-16s %-32s %6d chars' % (n, len(todo), key, title, len(txt)))
        json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        time.sleep(2.5)


if __name__ == '__main__':
    main()
