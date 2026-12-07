#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L.519 v1 校验：体例版本 / 信度四轴 / 拼装字段 / 术语回源 / M5 徽标 / 偈颂策略。"""

import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FILES = [os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_trilingual_segments.json')] + [
    os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_trilingual_segments_ch%d.json' % n)
    for n in (14, 15, 16, 17, 18, 19)
]
AXES = ('忠实度', '术语', '完整度', '文体')


def main():
    errors, warnings = [], []
    translated = annotated = 0
    grades = {}
    for path in FILES:
        if not os.path.exists(path):
            continue
        d = json.load(open(path, encoding='utf-8'))
        ch = (d.get('chapter') or {}).get('tibetan_no')
        for s in d.get('segments') or []:
            if not (s.get('zh') or s.get('en')):
                continue
            translated += 1
            tag = 'ch%s seg%s' % (ch, s.get('no'))
            if s.get('style_version') != 'v1':
                errors.append('%s: style_version != v1' % tag)
            conf = s.get('confidence') or {}
            for a in AXES:
                if not conf.get(a):
                    errors.append('%s: confidence missing %s' % (tag, a))
            if not conf.get('grade'):
                errors.append('%s: confidence missing grade' % tag)
            grades[conf.get('grade', '?')] = grades.get(conf.get('grade', '?'), 0) + 1
            if not s.get('zh_compose'):
                errors.append('%s: zh_compose missing' % tag)
            ann = s.get('annotations') or []
            if ann:
                annotated += 1
            zh = s.get('zh') or ''
            bo = s.get('bo') or ''
            for a in ann:
                if a.get('bo') and a['bo'] not in bo:
                    errors.append('%s: annotation bo not in source: %s' % (tag, a['bo']))
                note = a.get('note') or ''
                if a.get('zh') and a['zh'] not in zh and not any(k in note for k in ('异文', '待核', '祖本')):
                    warnings.append('%s: term %s not in zh (note: %s)' % (tag, a['zh'], note[:40]))
            if '香炉' in zh or '香爐' in zh:
                errors.append('%s: forbidden term 香炉/香爐 in zh' % tag)
            if ch == 18 and s.get('no') == 5:
                if s.get('status') != 'needs_review':
                    errors.append('ch18 seg5: status must be needs_review')
                if not s.get('m5_draft'):
                    errors.append('ch18 seg5: m5_draft missing')
                if not s.get('m5_review'):
                    errors.append('ch18 seg5: m5_review checklist missing')
                if not s.get('zh_badge'):
                    errors.append('ch18 seg5: M5 badge missing')
            if ch == 18 and s.get('no') == 6 and ('一萬' in zh or '萬道' in zh):
                errors.append('ch18 seg6: number not normalized (一萬/萬道)')
            w = s.get('window') or [0, 0]
            if w[1] > w[0] and not s.get('verse_policy'):
                errors.append('%s: verse window without verse_policy' % tag)
    report = {
        'batch': 'L.519 v1', 'translated': translated, 'annotated': annotated,
        'grades': grades, 'errors': errors, 'warnings': warnings,
        'status': 'PASS' if not errors else 'FAIL',
    }
    out = os.path.join(ROOT, 'data/translation/tibetan_avatamsaka_v1_verify_L519.json')
    open(out, 'w', encoding='utf-8').write(json.dumps(report, ensure_ascii=False, indent=1))
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())