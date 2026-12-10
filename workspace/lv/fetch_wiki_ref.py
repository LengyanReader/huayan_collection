# -*- coding: utf-8 -*-
"""Fetch supplementary tier-D reference: en.wikipedia article on The Secret of the Golden Flower."""
import datetime
import json
import os
import sys
import time

import requests

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sources')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = {'User-Agent': 'huayan_collection-lv-research/0.1 (low-rate manual research)'}
API = 'https://en.wikipedia.org/w/api.php'

TITLE = 'The Secret of the Golden Flower'
sess = requests.Session()
sess.proxies.update(PROXY)
sess.headers.update(UA)

for attempt in range(6):
    try:
        r = sess.get(API, params={'action': 'query', 'prop': 'extracts|revisions',
                                  'explaintext': 1, 'titles': TITLE, 'redirects': 1,
                                  'rvprop': 'ids|timestamp', 'format': 'json',
                                  'formatversion': '2'}, timeout=60)
        if r.status_code == 200:
            d = r.json()
            page = d['query']['pages'][0]
            txt = page.get('extract') or ''
            rid = page['revisions'][0]['revid']
            break
        print('status', r.status_code)
    except Exception as e:
        print('err', type(e).__name__)
    time.sleep(6)
else:
    raise SystemExit('failed')

open(os.path.join(OUT, 'wiki_golden_flower.txt'), 'w', encoding='utf-8', newline='\n').write(txt)
mpath = os.path.join(HERE, 'manifest.json')
manifest = json.load(open(mpath, encoding='utf-8'))
manifest['wiki_golden_flower'] = {
    'title': TITLE,
    'url': 'https://en.wikipedia.org/wiki/' + TITLE.replace(' ', '_'),
    'revid': rid,
    'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
    'chars': len(txt), 'edition': 'English Wikipedia 條目（非一手史料）',
    'evidence_tier': 'D', 'usable_for_quotes': False,
    'edition_note': '百科條目，僅作西傳線索；不作文本引文，正文只標〔線索〕。',
    'method': 'export',
}
json.dump(manifest, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('OK', len(txt))
print(txt[:2500])
