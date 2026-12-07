# -*- coding: utf-8 -*-
"""Probe zh.wikisource for candidate Zhuangzi-related titles."""
import sys
import json
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhuangzi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

CANDIDATES = [
    # 內篇
    '莊子/逍遙遊', '莊子/齊物論', '莊子/養生主', '莊子/人間世', '莊子/德充符',
    '莊子/大宗師', '莊子/應帝王',
    # 外篇
    '莊子/駢拇', '莊子/馬蹄', '莊子/胠篋', '莊子/在宥', '莊子/天地', '莊子/天道',
    '莊子/天運', '莊子/刻意', '莊子/繕性', '莊子/秋水', '莊子/至樂', '莊子/達生',
    '莊子/山木', '莊子/田子方', '莊子/知北遊',
    # 雜篇
    '莊子/庚桑楚', '莊子/徐無鬼', '莊子/則陽', '莊子/外物', '莊子/寓言',
    '莊子/讓王', '莊子/盜跖', '莊子/說劍', '莊子/漁父', '莊子/列禦寇', '莊子/天下',
    # 註疏與版本
    '莊子注', '莊子 (四庫全書本)', '南華真經', '南華真經註疏', '莊子集解',
    '莊子集釋', '莊子口義', '莊子內篇註', '莊子解', '莊子翼', '莊子南華經解',
    '莊子因', '藥地炮莊', '莊子通', '莊子平議', '莊子獨見',
    # 史傳目錄
    '史記 (維基文庫點校本)/卷063', '漢書/卷030', '隋書 (四庫全書本)/卷34',
    '經典釋文 (四庫全書本)/卷01', '經典釋文/序錄',
    # 先秦兩漢評論
    '荀子/解蔽篇', '淮南子/修務訓', '淮南子/要略', '韓非子/喻老',
    # 魏晉玄學與佛教交涉
    '世說新語/文學', '養生論', '大人先生傳', '莊子序', '南華真經疏序',
    # 唐宋以降
    '朱子語類/125', '唐會要/卷050', '舊唐書/卷9', '宋史/卷462',
    '船山遺書/莊子解', '船山遺書/莊子通', '憨山老人夢遊集/卷',
    # 道教化
    '唐玄宗御註道德真經', '猶龍傳',
]


def main():
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    found, missing = [], []
    for i in range(0, len(CANDIDATES), 20):
        batch = CANDIDATES[i:i + 20]
        r = sess.get(API, params={'action': 'query', 'format': 'json', 'titles': '|'.join(batch),
                                  'prop': 'info'}, timeout=90)
        data = r.json()['query']['pages']
        bytitle = {}
        for pid, page in data.items():
            bytitle[page['title']] = page
        for t in batch:
            p = bytitle.get(t)
            if p is None:
                for k, v in bytitle.items():
                    if k.replace(' ', '_') == t.replace(' ', '_'):
                        p = v
            if p and 'missing' not in p:
                found.append((t, p['title'], p.get('length')))
            else:
                missing.append(t)
    print('FOUND %d' % len(found))
    for t, real, ln in found:
        print('  OK  %-32s -> %-32s %s' % (t, real, ln))
    print('MISSING %d' % len(missing))
    for t in missing:
        print('  --  ' + t)
    json.dump({'found': found, 'missing': missing},
              open('probe_result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
