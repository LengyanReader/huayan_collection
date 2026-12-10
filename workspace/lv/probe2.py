# -*- coding: utf-8 -*-
"""Print heads of candidate pages to plan the source corpus."""
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = {'User-Agent': 'huayan_collection-lv-research/0.1 (low-rate manual research)'}

TITLES = [
    '呂祖志/卷一', '呂祖志/卷二', '呂祖志/卷三',
    '呂祖全書 (32卷本)/凡例', '呂祖全書 (32卷本)/序', '呂祖全書 (32卷本)/卷一',
    '呂祖全書 (32卷本)/卷二', '呂祖全書 (32卷本)/卷三', '呂祖全書 (32卷本)/卷十二',
    '呂祖全書 (32卷本)/卷二十九', '呂祖全書 (32卷本)/卷三十二',
    '呂祖本傳', '純陽真人渾成集', '呂祖年譜海山奇遇',
    '純陽帝君神化妙通紀', '金蓮正宗記/卷一', '歷世真仙體道通鑑/45',
    '能改齋漫錄/卷十八', '宋史/卷457', '岳陽風土記', '全唐詩/卷858',
    '鍾呂傳道集', '秘傳正陽真人靈寶畢法', '太乙金華宗旨',
    '大朝重建大純陽萬壽宮之碑', '上陽子金丹大要仙派', '呂祖心經',
]

for t in TITLES:
    try:
        r = requests.get(API, params={'action': 'query', 'prop': 'extracts',
                                      'explaintext': 1, 'titles': t,
                                      'redirects': 1, 'format': 'json'},
                         proxies=PROXY, headers=UA, timeout=40)
        if r.status_code != 200:
            print('HTTP', r.status_code, t)
            time.sleep(3)
            continue
        pages = r.json().get('query', {}).get('pages', {})
        for pid, p in pages.items():
            if 'missing' in p:
                print('=== MISSING', t)
                continue
            ex = (p.get('extract') or '').strip().replace('\n', ' | ')
            print('===', p.get('title'), len(ex))
            print('   ', ex[:260])
    except Exception as e:
        print('ERR', t, e)
    time.sleep(2.5)
