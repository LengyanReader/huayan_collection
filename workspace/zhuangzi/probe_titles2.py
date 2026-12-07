# -*- coding: utf-8 -*-
"""Second probe: search wikisource for editions/commentaries with subpage structures."""
import sys
import json
import requests

sys.stdout.reconfigure(encoding='utf-8')
PROXY = {'http': 'http://127.0.0.1:7890', 'https': 'http://127.0.0.1:7890'}
UA = 'huayan_collection-zhuangzi-research/0.1 (low-rate manual research)'
API = 'https://zh.wikisource.org/w/api.php'

QUERIES = [
    '莊子集解', '莊子注 郭象', '南華真經 四庫', '南華真經註疏 卷一',
    '經典釋文 敘錄', '莊子口義', '憨山 莊子內篇註', '莊子翼',
    '宋史 徽宗 莊子 微妙元通真君', '莊子闕誤', '莊子義證', '莊子解故',
    '郭象 莊子序', '逍遙遊 支遁', '莊子 司馬彪', '南華真人',
]


def search(sess, q):
    r = sess.get(API, params={'action': 'query', 'format': 'json', 'list': 'search',
                              'srsearch': q, 'srlimit': 8, 'srnamespace': 0}, timeout=90)
    return [x['title'] for x in r.json()['query']['search']]


def main():
    sess = requests.Session()
    sess.proxies.update(PROXY)
    sess.headers.update({'User-Agent': UA})
    out = {}
    for q in QUERIES:
        try:
            hits = search(sess, q)
        except Exception as e:
            hits = ['ERR %s' % e]
        out[q] = hits
        print('== %s' % q)
        for h in hits:
            print('   ' + h)
    json.dump(out, open('probe_result2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
