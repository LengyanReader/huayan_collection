from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MANIFEST = HERE / 'manifest.json'
OUTPUT_JSON = HERE / 'term-audit.json'
OUTPUT_MD = HERE / 'term-audit.md'
TERMS = ('道家', '道教', '道學', '黄老', '黃老', '方術', '方术', '道術', '道术')
WEB_CONTENT_START = {
    'sep_religious_daoism_2023': 7,
    'pku_sanjiao_workshop_2018': 5,
    'nopss_daoist_xinxing_2024': 9,
    'scu_zhan_shichuang_2016': 5,
    'fudan_mawangdui_2024': 5,
    'wuhan_guodian_jizi': 10,
    'chinakongzi_guodian_lecture': 9,
}
GENERATED_HEADER_START = {
    'cuhk_dao_gloss': 2,
    'cuhk_jia_forms': 3,
    'cuhk_dao_forms': 3,
    'guanghongmingji_zhanglu': 3,
    'hongmingji_wudoumi': 3,
    'hongmingji_minghao_note': 3,
}


def resolve_snapshot(key: str, item: dict) -> Path:
    local = item.get('local_path')
    if not local:
        return HERE / 'sources' / f'{key}.txt'
    path = Path(local)
    if path.is_absolute():
        return path
    if local.startswith('sources/'):
        return HERE / local
    return ROOT / local


def content_lines(key: str, path: Path) -> tuple[list[str], int, str]:
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    start = WEB_CONTENT_START.get(key, GENERATED_HEADER_START.get(key, 1))
    note = ''
    first = next((line.strip() for line in lines if line.strip()), '')
    if key not in WEB_CONTENT_START and key not in GENERATED_HEADER_START and first.startswith('{{header'):
        start = next((i + 2 for i, line in enumerate(lines) if line.strip() == '}}'), 1)
        note = '已剔除維基文庫 header 模板。'
    elif start > 1:
        note = f'已剔除前 {start - 1} 行生成標題或定位信息。'
    if 'note' in path.stem or key == 'hongmingji_minghao_note':
        note = (note + ' ' if note else '') + '本快照為注文，不併入正文用例。'
    elif path.stem.startswith(('guanghongmingji_', 'hongmingji_')):
        note = (note + ' ' if note else '') + '外部佛教論辯文本，非道教自述。'
    return lines[start - 1:], start, note


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    sources = manifest
    totals = Counter()
    by_tier = {tier: Counter() for tier in 'ABCD'}
    records = []
    source_rows = []
    for key, item in sources.items():
        if item.get('usable_for_quotes') is False:
            continue
        path = resolve_snapshot(key, item)
        lines, start, note = content_lines(key, path)
        strip_parenthetical_notes = path.parent.name in {'rujia_mengzi', 'zhuzi_xunzi'}
        if strip_parenthetical_notes:
            note = (note + ' ' if note else '') + '整理本圓括號內補注剔除，不併入正文用例。'
        counts = Counter()
        contexts = {term: [] for term in TERMS}
        for offset, original_line in enumerate(lines):
            if original_line.lstrip().startswith('#'):
                continue
            line = re.sub(r'\([^)]*\)', '', original_line) if strip_parenthetical_notes else original_line
            for term in TERMS:
                for match in re.finditer(re.escape(term), line):
                    counts[term] += 1
                    totals[term] += 1
                    tier = item['evidence_tier']
                    by_tier[tier][term] += 1
                    if contexts[term] and contexts[term][-1]['line'] == offset + start:
                        contexts[term][-1]['occurrences'] += 1
                    else:
                        contexts[term].append({
                            'line': offset + start,
                            'text': line,
                            'occurrences': 1,
                        })
        records.append({
            'key': key,
            'title': item['title'],
            'evidence_tier': item['evidence_tier'],
            'path': str(path.relative_to(ROOT)).replace('\\', '/'),
            'note': note,
            'counts': dict(counts),
            'contexts': contexts,
        })
        if counts:
            source_rows.append((key, item['title'], item['evidence_tier'], path, counts, contexts, note))

    OUTPUT_JSON.write_text(json.dumps({
        'scope': '48 個未隔離快照；只作檢索線索，不推定歷史頻率、學派規模或同期自名。',
        'method': '按快照逐行檢索；已知網頁元數據、維基 header、生成標題與整理本圓括號補注剔除；原典序、提要、注文與正文不自動分層。',
        'totals': dict(totals),
        'by_tier': {tier: dict(counts) for tier, counts in by_tier.items()},
        'sources': records,
    }, ensure_ascii=False, indent=2), encoding='utf-8')

    lines = [
        '# 道家篇術語檢索審計',
        '',
        '> 日期：2026-11-30。範圍：manifest 中 48 個未隔離快照。',
        '> 用途：尋找需逐條判斷的語境，不把檢索次數當作歷史頻率、學派規模或群體自名。',
        '> 方法：已知網頁元數據、維基 header、生成標題與整理本圓括號補注按規則剔除；原典序、提要、注文與正文不自動分層，命中仍須人工判讀。',
        '',
        '## 總量與層級',
        '',
        '| 術語 | 全部 | A | B | C | D |',
        '|---|---:|---:|---:|---:|---:|',
    ]
    for term in TERMS:
        lines.append(f"| {term} | {totals[term]} | " + ' | '.join(str(by_tier[tier][term]) for tier in 'ABCD') + ' |')
    lines.extend([
        '',
        'A 為同期出土文字及其整理，B 為傳世先秦兩漢文本，C 為後世字書、目錄、宗教文獻與外部論辯，D 為現代學術解釋。',
        '同一段文字可同時含多個術語，故各術語數量不可相加為「道教」出現總次數。',
        '',
        '## 人工判讀要目',
        '',
        f"- B 層「道家」{by_tier['B']['道家']} 次，集中於《史記》與《漢書》；只能證明漢代史書與目錄的分類用語，不能證明先秦已有同名學派，更不是全語料的最早用例普查。",
        f"- B 層「道教」{by_tier['B']['道教']} 次，是本次有限快照的觀察，不是先秦兩漢全語料中「絕無此詞」的證明。",
        f"- B 層「道術」{by_tier['B']['道術']} 次見於《莊子》《呂氏春秋》《漢書》，多指方法、途徑或治道，不能直接等同於制度宗教。",
        f"- B 層「方術」{by_tier['B']['方術']} 次見《莊子·天下》開篇，是統稱諸種方技之術，不是「道教」的同義詞。",
        f"- B 層「黃老」{by_tier['B']['黃老']} 次均見《史記》，需分別判讀其學術傳承與治國術語，不能自動擴張為宗教組織。",
        f"- C 層「道教」{by_tier['C']['道教']} 次語義並不一致：《牟子理惑論》以五經為「道教」是教化義；《弘明集》《廣弘明集》是佛教外部論辯；《道教義樞》與兩條戒律文本則屬後世宗教文獻。",
        f"- C 層「道學」{by_tier['C']['道學']} 次中，《爾雅》的「道學也」不是學派名稱，《廣弘明集》的「始立道學」也是外部論辯分類，不能與宋明道學或道教義學混用。",
        f"- C 層「道家」{by_tier['C']['道家']} 次中，《廣弘明集》「厥品有三」是佛教方面的三分法；《正一法文天師教戒科經》的「大道家令戒」還須按題名與上下文判讀，不能逕作學派自名。",
        '- D 層的大量命中只反映五篇中文現代材料各自的用語習慣：詹石窗採寬義「道教」，國家社科成果摘要強調黃老過渡，北大工作坊集中討論劉宋「經教道教」，三者不是同一分期口徑。',
        '- A 層兩項為權威數字字庫所列出土字例目錄，不載這些詞；零命中不能推論出土文獻中不存在相關觀念或名稱。',
        '',
        '## 逐來源命中',
        '',
    ])
    for key, title, tier, path, counts, contexts, note in source_rows:
        lines.append(f"### {key} · {tier}")
        lines.append('')
        lines.append(f"- 文本：{title}")
        lines.append(f"- 快照：`{path.relative_to(ROOT).as_posix()}`")
        if note:
            lines.append(f'- 邊界：{note}')
        lines.append('- 命中：' + '、'.join(f'{term} {counts[term]}' for term in TERMS if counts[term]))
        lines.append('')
        for term in TERMS:
            if not counts[term]:
                continue
            lines.append(f'**{term}**')
            lines.append('')
            for context in contexts[term][:3]:
                text = context['text'].strip()
                pos = text.find(term)
                begin = max(0, pos - 60)
                end = min(len(text), pos + len(term) + 100)
                excerpt = ('…' if begin else '') + text[begin:end] + ('…' if end < len(text) else '')
                suffix = f"（本行 {context['occurrences']} 次）" if context['occurrences'] > 1 else ''
                lines.append(f"- L{context['line']}{suffix}：{excerpt}")
            if counts[term] > 3:
                lines.append(f'- 其餘 {counts[term] - 3} 條見 `term-audit.json`。')
            lines.append('')
    lines.extend([
        '## 判讀限制',
        '',
        '- 本表不提供時間序列，也不把漢代目錄中的「道家」倒推為先秦學派自名。',
        '- 「道教」二字在後世文獻中的出現，不能單獨證明漢末已有統一宗教認同。',
        '- 「方術」「道術」「黃老」與「道教」各有語境，須結合成書層次、作者、儀式與組織證據。',
        '- 維基文庫數字代本非校勘底本；異體字與正文／注文差異各依快照，不靜默歸一。',
        '',
    ])
    OUTPUT_MD.write_text('\n'.join(lines), encoding='utf-8')
    print(f'可直引快照：{len(records)}')
    print('總量：' + '、'.join(f'{term} {totals[term]}' for term in TERMS))
    print(f'輸出：{OUTPUT_MD}')
    print(f'完整語境：{OUTPUT_JSON}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
