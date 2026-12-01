# -*- coding: utf-8 -*-
"""Search zh.wikisource.org titles (via local proxy)."""
import sys
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
API = 'https://zh.wikisource.org/w/api.php'
UA = 'huayan_collection-ruxue-research/0.1 (low-rate manual research)'

QUERIES = ['荀子 勸學', '荀子 性惡', '傳習錄', '明夷待訪錄', '春秋左氏傳 隱公',
           '象山', '二程', '朱子語類', '春秋繁露', '近思錄', '日知錄', '文史通義']


def main():
    for q in QUERIES:
        params = {'action': 'query', 'format': 'json', 'formatversion': '2',
                  'list': 'search', 'srsearch': q, 'srlimit': '8', 'srnamespace': '0'}
        try:
            r = requests.get(API, params=params, proxies=PROXY, timeout=40,
                             headers={'User-Agent': UA})
            data = r.json()
        except Exception as e:
            print('ERR %s: %s' % (q, e))
            continue
        print('== %s' % q)
        for it in data.get('query', {}).get('search', []):
            print('   %s' % it['title'])


if __name__ == '__main__':
    main()
