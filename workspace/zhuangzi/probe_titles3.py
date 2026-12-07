# -*- coding: utf-8 -*-
"""Third probe (slow, backoff): confirm exact titles for editions and imperial honours."""
import sys
import time
import json
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhuangzi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

TITLES = [
    '莊子注序', '莊子解故', '南華真經註疏', '南華真經註疏/卷一',
    '經典釋文 (四部叢刊本)/卷第一', '莊子內篇註/卷一', '莊子內篇註',
    '莊子翼 (四庫全書本)', '莊子翼 (四庫全書本)/卷01', '莊子翼 (四庫全書本)/闕誤',
    '莊子口義 (四庫全書本)/卷01', '南華真經口義',
    '歷世真仙體道通鑑/6', '宋史/卷021', '宋史/卷022', '新唐書/卷059',
    '通志 (四庫全書本)/卷067', '宋史/卷205', '莊子章義序',
]


def get(sess, titles):
    for attempt in range(4):
        try:
            r = sess.get(API, params={'action': 'query', 'format': 'json',
                                      'titles': '|'.join(titles), 'prop': 'info'}, timeout=90)
            if r.status_code == 200 and r.text.lstrip().startswith('{'):
                return r.json()['query']['pages']
        except Exception as e:
            print('  retry %s' % e)
        time.sleep(8 * (attempt + 1))
    return None


def main():
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    for i in range(0, len(TITLES), 6):
        batch = TITLES[i:i + 6]
        pages = get(sess, batch)
        if pages is None:
            print('FAILED batch', batch)
            continue
        by = {}
        for pid, p in pages.items():
            by[p['title'].replace(' ', '_')] = p
        for t in batch:
            p = by.get(t.replace(' ', '_'))
            if p and 'missing' not in p:
                print('  OK  %-34s %7s' % (t, p.get('length')))
            else:
                print('  --  %s' % t)
        time.sleep(2.5)
        json.dump(by, open('probe_result3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
