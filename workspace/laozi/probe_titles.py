# -*- coding: utf-8 -*-
"""Probe zh.wikisource pages in small, throttled batches."""
import json
import sys
import time
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-laozi-research/0.1 (low-rate manual research)'

TITLES = [
    '老子', '道德經', '老子河上公章句', '老子想爾注', '唐玄宗御註道德真經',
    '大明太祖高皇帝御註道德真經', '史記 (維基文庫點校本)/卷063',
    '史記 (維基文庫點校本)/卷047', '史記 (維基文庫點校本)/卷130', '漢書/卷030',
    '漢書/卷062', '隋書 (四庫全書本)/卷34', '舊唐書/卷024', '舊唐書/卷009',
    '新唐書/卷044', '宋史/卷105', '宋史/卷008', '魏書/卷114', '明史/卷050',
    '韓非子/解老', '韓非子/喻老', '莊子/天下', '荀子/天論', '淮南子/道應訓',
    '論衡 (四庫全書本)/卷007', '論衡 (四庫全書本)/卷024', '列仙傳/卷上', '神仙傳/卷001',
    '唐會要/卷050', '禮記/曾子問', '經典釋文/卷一', '朱子語類/卷125',
    '全後漢文/卷062', '全後漢文/卷063', '弘明集/卷一', '老子銘', '猶龍傳',
    '混元聖紀', '太上老君說常清靜經', '太上感應篇', '道德經古本篇', '老子翼', '老子衍',
]

sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update({'User-Agent': UA})

for title in TITLES:
    for attempt in range(3):
        try:
            r = sess.get('https://zh.wikisource.org/w/api.php',
                         params={'action': 'query', 'format': 'json', 'titles': title,
                                 'redirects': '1', 'prop': 'info'},
                         timeout=40)
            if r.status_code != 200:
                print('HTTP %s  %s' % (r.status_code, title))
                time.sleep(5 + attempt * 5)
                continue
            data = r.json()
            break
        except Exception as e:
            print('ERR    %s  %s' % (title, e))
            time.sleep(5 + attempt * 5)
    else:
        continue
    pages = data.get('query', {}).get('pages', {})
    for pid, p in pages.items():
        if pid == '-1':
            print('MISS   %s' % title)
        else:
            print('OK     %-42s -> %-40s %7s bytes' % (title, p.get('title'), p.get('length')))
    time.sleep(1.2)
