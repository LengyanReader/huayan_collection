# -*- coding: utf-8 -*-
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTROL_PATH = ROOT / "data/research/l539_canonical_controls.json"
SUTRA_PATH = ROOT / "web/demo/data/sutra/c80/p022.json"
OUT_PATH = ROOT / "data/alignment/l539_p22_opening_alignment.json"
FOLIO = re.compile(r"\[[0-9]+[ab](?:\.[0-9]+)?\]")
HAN = re.compile(r"[\u3400-\u9fff]")
SHAD_UNIT = re.compile(r"[^།]+(?:།+)?")


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def compact(text):
    return re.sub(r"\s+", "", text)


def norm(text):
    return compact(FOLIO.sub("", text))


def compact_map(text):
    chars = []
    positions = []
    for index, char in enumerate(text):
        if char.isspace():
            continue
        chars.append(char)
        positions.append(index)
    return "".join(chars), positions


def locate_unique(text, anchor):
    start = text.find(anchor)
    if start < 0 or text.find(anchor, start + 1) >= 0:
        raise SystemExit("Chinese anchor missing or non-unique: %s" % anchor)
    return start


def chinese_span(paragraphs, paragraph_no, anchor):
    raw = paragraphs[paragraph_no - 1]
    joined, positions = compact_map(raw)
    start = locate_unique(joined, anchor)
    end = start + len(anchor)
    return {
        "paragraph_no": paragraph_no,
        "paragraph_label": "P%02d" % paragraph_no,
        "anchor_compact": anchor,
        "text_raw": raw[positions[start]:positions[end - 1] + 1],
        "text_compact": anchor,
        "paragraph_raw_start": positions[start],
        "paragraph_raw_end": positions[end - 1] + 1,
        "paragraph_compact_start": start,
        "paragraph_compact_end": end,
        "sha256": sha256_text(anchor),
    }


def build_document():
    controls = json.loads(CONTROL_PATH.read_text(encoding="utf-8"))
    chapter = controls["chapters"]["22"]
    tibetan = controls["tibetan_chapters"]["22"]
    source_path = ROOT / tibetan["source_path"]
    source_bytes = source_path.read_bytes()
    if hashlib.sha256(source_bytes).hexdigest() != tibetan["source_sha256"]:
        raise SystemExit("Tibetan source SHA-256 differs")
    raw = source_path.read_text(encoding="utf-8")
    start = raw.index(tibetan["marker"]) + len(tibetan["marker"])
    end = raw.index(tibetan["end_marker"], start)
    if (start, end) != (tibetan["start"], tibetan["end"]):
        raise SystemExit("Tibetan chapter bounds differ")
    body = raw[start:end]
    normalized = norm(body)
    if len(normalized) != tibetan["norm_chars"] or sha256_text(normalized) != tibetan["norm_sha256"]:
        raise SystemExit("Tibetan normalized chapter differs")
    opening = normalized[:tibetan["name_list_chars"]]
    if len(opening) != 471 or sha256_text(opening) != tibetan["name_list_sha256"]:
        raise SystemExit("Tibetan 471-character opening differs")
    units = SHAD_UNIT.findall(opening)
    if len(units) != 22 or "".join(units) != opening:
        raise SystemExit("Tibetan shad unit segmentation differs")

    normalized_chars = []
    normalized_positions = []
    index = 0
    while index < len(body):
        folio = FOLIO.match(body, index)
        if folio:
            index = folio.end()
            continue
        if body[index].isspace():
            index += 1
            continue
        normalized_chars.append(body[index])
        normalized_positions.append(start + index)
        index += 1
    if "".join(normalized_chars) != normalized:
        raise SystemExit("Tibetan offset map differs")

    unit_records = []
    cursor = 0
    for number, text in enumerate(units, 1):
        finish = cursor + len(text)
        raw_start = normalized_positions[cursor]
        raw_end = normalized_positions[finish - 1] + 1
        folios = FOLIO.findall(raw, 0, raw_start)
        unit_records.append({
            "unit_id": "T%02d" % number,
            "no": number,
            "bo": text,
            "bo_raw": raw[raw_start:raw_end],
            "norm_start": cursor,
            "norm_end": finish,
            "source_char_start": raw_start,
            "source_char_end": raw_end,
            "folio": folios[-1] if folios else tibetan["folio_before_marker"],
            "chars": len(text),
            "sha256": sha256_text(text),
            "source_verified": True,
            "semantic_status": "unreviewed",
        })
        cursor = finish

    sutra_bytes = SUTRA_PATH.read_bytes()
    sutra = json.loads(sutra_bytes.decode("utf-8"))
    if sutra.get("p") != 22 or len(sutra.get("segs", [])) != 1:
        raise SystemExit("P22 sutra data shape differs")
    paragraphs = sutra["segs"][0]["paras"]
    if len(paragraphs) != chapter["paragraphs"]:
        raise SystemExit("P22 paragraph count differs")
    all_compact = compact("".join(paragraphs))
    if sha256_text(all_compact) != chapter["compact_sha256"]:
        raise SystemExit("P22 compact canonical SHA-256 differs")
    if len(HAN.findall(paragraphs[0])) != 13 or len(HAN.findall(paragraphs[1])) != 54:
        raise SystemExit("P01/P02 CJK counts differ")
    opening_paragraphs = paragraphs[:2]
    opening_raw = "".join(opening_paragraphs)
    opening_compact = compact(opening_raw)

    definitions = [
        ("R01", [1, 2], (1, "爾時，功德林菩薩復告諸菩薩言："), "2:1", "structural_candidate",
         "藏文两单元合为汉语一句；主语与告语分列。"),
        ("R02", [3], (2, "「佛子！"), "1:1_with_zh_quote", "structural_candidate",
         "汉语引号属于汉译书面标记，不要求藏文有对应字符。"),
        ("R03", [4], (2, "菩薩摩訶薩有十種藏，"), "1:1_with_linebreak", "structural_candidate",
         "汉译源行在「菩薩／摩訶薩」间换行；text_raw 保留原换行，定位按去空白锚点。"),
        ("R04", [5, 6, 7, 8], (2, "過去、未來、現在諸佛，"), "4:1_reordered", "structural_candidate",
         "藏文先诸佛后三世，汉语先三世后诸佛；按意群对应，不逐词硬配。"),
        ("R05", [8, 9, 10], (2, "已說、當說、今說。"), "3:1_overlap_aspect_order_pending", "pending_review",
         "与R04共用T08；text_raw 保留汉译原换行，汉语已／當／今与藏文句式的时体、次序不强行一对一。"),
        ("R06", [11], (2, "何等為十？"), "1:1", "structural_candidate", "问数句结构对应。"),
        ("R07", [12], (2, "所謂："), "1:1", "structural_candidate", "列举引导语对应。"),
        ("R08", [13], (2, "信藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第一项，按位置候选。"),
        ("R09", [14], (2, "戒藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第二项，按位置候选。"),
        ("R10", [15], (2, "慚藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第三项，按位置候选。"),
        ("R11", [16], (2, "愧藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第四项，按位置候选。"),
        ("R12", [17], (2, "聞藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第五项，按位置候选。"),
        ("R13", [18], (2, "施藏、"), "1:1_position_candidate", "position_candidate", "十藏名单第六项，按位置候选。"),
        ("R14", [19, 20, 21, 22], (2, "慧藏、念藏、持藏、辯藏，"), "4:4_item_mapping_pending", "pending_review",
         "后四名只确认同属名单末四项，不逐项判定藏汉译名；第十名源字形另待藏文校勘。"),
        ("R15", [], (2, "是為十。"), "zh_only_in_window", "no_counterpart_in_window",
         "471字符窗止于第十名及藏文续读助词，窗内未见汉语「是為十」的独立对应句。"),
    ]

    relations = []
    chinese_compact_cursor = 0
    covered_units = set()
    covered_chinese_ranges = []
    for relation_id, bo_ids, chinese_spec, relation_type, status, note in definitions:
        paragraph_no, anchor = chinese_spec
        span = chinese_span(opening_paragraphs, paragraph_no, anchor)
        if paragraph_no == 1:
            absolute_start = 0
        else:
            absolute_start = len(opening_paragraphs[0])
        absolute_start += span["paragraph_compact_start"]
        absolute_end = absolute_start + len(anchor)
        if absolute_start != chinese_compact_cursor:
            raise SystemExit("Chinese relation coverage gap/overlap at %s" % relation_id)
        chinese_compact_cursor = absolute_end
        covered_chinese_ranges.append([absolute_start, absolute_end])
        covered_units.update(bo_ids)
        relation = {
            "relation_id": relation_id,
            "bo_unit_ids": ["T%02d" % number for number in bo_ids],
            "bo_text": "".join(unit_records[number - 1]["bo"] for number in bo_ids),
            "zh": span,
            "relation_type": relation_type,
            "status": status,
            "semantic_review": "pending_human_review",
            "note": note,
        }
        if bo_ids:
            relation["bo_norm_start"] = unit_records[bo_ids[0] - 1]["norm_start"]
            relation["bo_norm_end"] = unit_records[bo_ids[-1] - 1]["norm_end"]
        relations.append(relation)
    if chinese_compact_cursor != len(opening_compact):
        raise SystemExit("Chinese P01/P02 not fully covered")
    if covered_units != set(range(1, 23)):
        raise SystemExit("Tibetan units not fully referenced")

    return {
        "id": "l539_p22_opening_alignment",
        "batch": "L.539",
        "date": "2026-11-29",
        "status": "trial_alignment_pending_human_review",
        "scope": "P22 XML P01–P02 ↔ T44-27 opening 471 norm chars",
        "source_verified": True,
        "semantic_alignment_verified": False,
        "tibetan_source": {
            "path": tibetan["source_path"],
            "sha256": tibetan["source_sha256"],
            "chapter": 27,
            "marker": tibetan["marker"],
            "end_marker": tibetan["end_marker"],
            "chapter_start": tibetan["start"],
            "chapter_end": tibetan["end"],
            "offset_units": "python_unicode_characters",
            "normalization": "remove bracketed folio markers, then remove all whitespace",
            "opening_chars": len(opening),
            "opening_sha256": sha256_text(opening),
            "segmentation": "shad runs retained with preceding text; 22 units concatenate exactly to opening",
            "unit_count": len(unit_records),
        },
        "chinese_source": {
            "authority": "CBETA T10n0279 XML canonical P22",
            "canonical_control": "data/research/l539_canonical_controls.json::chapters.22",
            "sutra_data": "web/demo/data/sutra/c80/p022.json",
            "sutra_data_sha256": hashlib.sha256(sutra_bytes).hexdigest(),
            "paragraph_scope": [1, 2],
            "raw_chars": len(opening_raw),
            "compact_chars": len(opening_compact),
            "compact_sha256": sha256_text(opening_compact),
            "cjk_by_paragraph": [13, 54],
            "coverage": "P01–P02 compact text covered once by ordered non-overlapping Chinese relation spans",
        },
        "verification_rule": "source_verified only means both language slices can be traced to their canonical source; it does not verify semantic equivalence",
        "units": unit_records,
        "relations": relations,
        "open_items": [
            "R05 三世说法句的时体与汉语次序需人工审校。",
            "R14 后四名不得据位置直接改判为汉语慧、念、持、辩。",
            "第十名藏文源字形需另作藏文校勘。",
            "本表未修改 tibetan_zhuhuju_b3.json 或 b5 对勘批 SSOT。",
        ],
        "generator": "scripts/l539_p22_opening_alignment.py",
    }


def main():
    parser = argparse.ArgumentParser(description="Build/check P22 opening Tibetan-Chinese trial alignment")
    parser.add_argument("--write", action="store_true", help="write generated JSON; default verifies existing JSON")
    args = parser.parse_args()
    document = build_document()
    rendered = json.dumps(document, ensure_ascii=False, indent=1) + "\n"
    if args.write:
        OUT_PATH.write_text(rendered, encoding="utf-8")
        print("WROTE %s" % OUT_PATH.relative_to(ROOT))
    else:
        if not OUT_PATH.exists():
            raise SystemExit("Missing %s; run with --write" % OUT_PATH.relative_to(ROOT))
        if OUT_PATH.read_text(encoding="utf-8") != rendered:
            raise SystemExit("Generated alignment differs from %s" % OUT_PATH.relative_to(ROOT))
        print("P22 opening alignment OK: 22 Tibetan units, 15 relations, 471/471 source chars; semantic review pending")


if __name__ == "__main__":
    main()
