# -*- coding: utf-8 -*-
"""Probe zh.wikisource.org for page existence (via local proxy).

Usage: python probe.py
Reads TITLES below, prints title -> EXISTS(len) / MISSING / ERROR.
"""
import sys
import json
import requests

sys.stdout.reconfigure(encoding='utf-8')

PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-ruxue-research/0.1 (contact: local user; low-rate manual research)'

TITLES = [
    '論語/學而第一', '論語/為政第二', '論語/八佾第三', '論語/里仁第四',
    '論語/公冶長第五', '論語/雍也第六', '論語/述而第七', '論語/泰伯第八',
    '論語/子罕第九', '論語/鄉黨第十', '論語/先進第十一', '論語/顏淵第十二',
    '論語/子路第十三', '論語/憲問第十四', '論語/衛靈公第十五', '論語/季氏第十六',
    '論語/陽貨第十七', '論語/微子第十八', '論語/子張第十九', '論語/堯曰第二十',
    '孟子/梁惠王上', '孟子/公孫丑上', '孟子/滕文公上', '孟子/離婁上',
    '孟子/萬章上', '孟子/告子上', '孟子/盡心上', '孟子/盡心下',
    '禮記/大學', '禮記/中庸', '禮記/禮運', '禮記/學記', '禮記/樂記', '禮記/曲禮上',
    '周易/乾', '周易/繫辭上', '周易/繫辭下', '尚書/堯典', '尚書/洪範',
    '詩經/關雎', '荀子/勸學', '荀子/性惡', '荀子/天論', '荀子/禮論', '荀子/非十二子',
    '春秋繁露', '原道', '太極圖說', '通書', '西銘', '正蒙',
    '傳習錄/上', '傳習錄/中', '傳習錄/下', '近思錄',
    '明夷待訪錄/原君', '日知錄', '孟子字義疏證', '二程遺書', '朱子語類', '象山先生全集',
    '文史通義', '讀通鑑論', '春秋左氏傳/隱公元年',
]


def main():
    out = {}
    for i in range(0, len(TITLES), 10):
        batch = TITLES[i:i + 10]
        params = {
            'action': 'query', 'format': 'json', 'formatversion': '2',
            'prop': 'info', 'titles': '|'.join(batch), 'redirects': '1',
        }
        try:
            r = requests.get(API, params=params, proxies=PROXY, timeout=40,
                             headers={'User-Agent': UA})
            data = r.json()
        except Exception as e:
            print('ERROR batch %d: %s' % (i, e))
            continue
        for p in data.get('query', {}).get('pages', []):
            t = p.get('title', '?')
            if p.get('missing'):
                print('MISSING  %s' % t)
            else:
                print('EXISTS   %s  (len=%s)' % (t, p.get('length')))
            out[t] = 'missing' if p.get('missing') else p.get('length')
    with open('probe_result.json', 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
