# -*- coding: utf-8 -*-
import sys, json, requests
sys.stdout.reconfigure(encoding='utf-8')
P = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-ruxue-research/0.1'
qs = [
    'The World of Thought in Ancient China Schwartz',
    'Disputers of the Tao Graham',
    'The Five Confucian Classics Nylan',
    'This Culture of Ours Bol',
]
for q in qs:
    try:
        r = requests.get('https://api.openalex.org/works',
                         params={'search': q, 'per-page': 3}, proxies=P, timeout=45,
                         headers={'User-Agent': UA})
        print('==', q, r.status_code)
        if r.status_code == 200:
            for w in r.json().get('results', [])[:3]:
                print('   ', w.get('publication_year'), '|', w.get('display_name')[:70],
                      '|', (w.get('primary_location') or {}).get('source', {}) and
                      ((w.get('primary_location') or {}).get('source') or {}).get('display_name'))
        else:
            print(r.text[:120])
    except Exception as e:
        print('ERR', q, e)
