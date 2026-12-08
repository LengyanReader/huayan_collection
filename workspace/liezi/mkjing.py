# -*- coding: utf-8 -*-
"""Derive clean 經文 snapshots from the Siku edition by removing 注/釋文.

張湛注 and 殷敬順釋文 are set in 〈…〉 in the Wikisource transcription of the
文淵閣《四庫全書》本.  Removing those spans yields the received text of the
eight chapters, which is then registered as a derived ('B') quotation source.
The derived files are named skqsj_NN.txt; the untouched skqs_NN.txt remain the
primary snapshots and are still hash-audited.
"""
import hashlib
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
MPATH = os.path.join(HERE, 'manifest.json')

NAMES = ['天瑞第一', '黃帝第二', '周穆王第三', '仲尼第四',
         '湯問第五', '力命第六', '楊朱第七', '說符第八']

for n in range(1, 9):
    key = 'skqs_%02d' % n
    text = open(os.path.join(SRC, key + '.txt'), encoding='utf-8').read()
    # drop running heads and edition lines
    text = re.sub(r'列子　卷[一二三四五六七八]', '', text)
    text = re.sub(r'卷[一二三四五六七八] →', '', text)
    text = re.sub(r'欽定四庫全書', '', text)
    text = re.sub(r'列子卷[一二三四五六七八]', '', text)
    text = re.sub(r'[晉晋]\s*張湛\s*[注註]', '', text)
    text = re.sub(r'唐\s*殷敬[慎順]\s*釋文', '', text)
    # remove annotations; repeat to catch any that became adjacent
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r'〈[^〈〉]*〉', '', text)
    out = []
    for line in text.split('\n'):
        line = line.strip()
        if line.startswith('此作品在全世界都属于公有领域') or line.startswith('Public domain'):
            continue
        if not line:
            if out and out[-1] != '':
                out.append('')
            continue
        out.append(line)
    text = '\n'.join(out).strip()
    text = re.sub(r'\n{3,}', '\n\n', text)
    if '〈' in text or '〉' in text:
        print('WARN leftover bracket in', key)
    open(os.path.join(SRC, 'skqsj_%02d.txt' % n), 'w', encoding='utf-8',
         newline='\n').write(text + '\n')
    b = open(os.path.join(SRC, 'skqsj_%02d.txt' % n), 'rb').read()
    manifest = json.load(open(MPATH, encoding='utf-8'))
    manifest['skqsj_%02d' % n] = {
        'title': '列子 (四庫全書本)/卷%d（經文）' % n,
        'url': 'https://zh.wikisource.org/wiki/' + '列子_(四庫全書本)/卷%d' % n,
        'revid': manifest.get(key, {}).get('revid'),
        'fetched_at': '2026-12-08',
        'chars': len(b.decode('utf-8')),
        'sha256': hashlib.sha256(b).hexdigest(),
        'edition': '文淵閣《四庫全書》本《列子》卷%d經文（張湛注、殷敬順釋文已刪）' % n,
        'evidence_tier': 'B',
        'usable_for_quotes': True,
        'edition_note': '自 skqs_%02d.txt 以程式刪去〈…〉注文而得；刪注規則與原始快照同批保存。' % n,
        'method': 'derive',
    }
    json.dump(manifest, open(MPATH, 'w', encoding='utf-8', newline='\n'),
              ensure_ascii=False, indent=1, sort_keys=True)
    print('skqsj_%02d  %6d chars  head: %s' % (n, len(text), text[:40].replace('\n', ' ')))
