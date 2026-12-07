import argparse
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from l539_canonical_controls import inner_text, local, locate_pin, visible_descendants

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
XML_PATH = ROOT / "data/references/cbeta/T10n0279.xml"
LEGACY_PATH = ROOT / "web/demo/data/sutra/c80/p025.json"
ARTICLE_PATH = ROOT / "docs/经学文献/华严经细读/第五会_兜率天宫_回向位/华严经细读_第二十五部_十回向品.md"
OUT_PATH = ROOT / "data/research/l539_p25_canonical_control.json"
ARTICLE_REL = ARTICLE_PATH.relative_to(ROOT).as_posix()
BASELINE_COMMIT = "bf8889e3051ab31b2a57e77e4c1263c60273be04"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
EDITORIAL_BRIDGE_LINES = {
    "〔大方廣佛華嚴經卷第二十三〕",
    "〔大方廣佛華嚴經卷第二十四〕",
    "〔于闐國三藏實叉難陀奉　制譯〕",
    "之二十迴向品第二十五之二",
}
CJK_RANGES = (
    (0x3400, 0x4DBF),
    (0x4E00, 0x9FFF),
    (0x20000, 0x2A6DF),
    (0x2A700, 0x2B73F),
    (0x2B740, 0x2B81F),
    (0x2B820, 0x2CEAF),
    (0x2CEB0, 0x2EBEF),
    (0x2EBF0, 0x2EE5F),
    (0x30000, 0x3134F),
    (0x31350, 0x323AF),
)
EXPECTED = {
    "xml_mulu_line": 11501,
    "volumes": list(range(23, 34)),
    "units": 191,
    "paragraphs": 181,
    "lg": 10,
    "l": 604,
    "p_cjk": 66767,
    "lg_cjk": 8456,
    "cjk": 75223,
    "bmp_cjk": 75218,
    "joined_chars": 91211,
    "joined_sha256": "b01bc11fab9362a3d001cbccb3c5d6aadf730a94fc8af8dddf6e92c8a1e37872",
    "compact_chars": 86514,
    "compact_sha256": "342291f2d298cc9506ba5c1cc6ec2a61c68406e64932a3164e1985477631a944",
    "cjk_sha256": "dbb55f9f1595deb51c4d0967bfb73ac2a30c58bac4d998432bbedaa8de8e2163",
}
EXPECTED_GAP = {
    "article_sha256": "6bd631cf2e737e07f3c27214704d5fae802d0ee9d2eae1a013be0fe1441a9a91",
    "historical_bracket_cjk": 1497,
    "exact_omitted_cjk": 1498,
    "omitted_compact_chars": 1737,
    "omitted_cjk_sha256": "f4a53d649aa5f6ac2fc175af73570393234e757ea03b883663cb918b28ea54f8",
    "omitted_compact_sha256": "ce7c6baba22aaa8c1a2a4bd26f908fb13a940bc6a533f1743dd9ef496d27b31a",
}


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def sha256_text(text):
    return sha256_bytes(text.encode("utf-8"))


def compact(text):
    return re.sub(r"\s+", "", text)


def is_han(char):
    point = ord(char)
    return any(start <= point <= end for start, end in CJK_RANGES)


def han_text(text):
    return "".join(char for char in text if is_han(char))


def extract_units(root):
    div = locate_pin(root, 25)
    volume = 23
    units = []
    for element in visible_descendants(div):
        tag = local(element.tag)
        if tag == "milestone" and element.attrib.get("unit") == "juan":
            volume = int(element.attrib["n"])
        elif tag in {"p", "lg"}:
            text = inner_text(element).strip()
            if not text:
                raise SystemExit("P25 contains an empty canonical unit")
            units.append({
                "no": len(units) + 1,
                "kind": tag,
                "volume": volume,
                "xml_id": element.attrib.get(XML_ID),
                "text": text,
                "compact": compact(text),
                "cjk": len(han_text(compact(text))),
                "l": sum(local(child.tag) == "l" for child in element.iter()),
            })
    return units


def summarize_volumes(units):
    summaries = []
    for volume in EXPECTED["volumes"]:
        selected = [unit for unit in units if unit["volume"] == volume]
        body = "".join(unit["compact"] for unit in selected)
        summaries.append({
            "volume": volume,
            "units": len(selected),
            "paragraphs": sum(unit["kind"] == "p" for unit in selected),
            "lg": sum(unit["kind"] == "lg" for unit in selected),
            "l": sum(unit["l"] for unit in selected),
            "cjk": len(han_text(body)),
            "bmp_cjk": sum(0x3400 <= ord(char) <= 0x9FFF for char in body),
            "compact_chars": len(body),
            "compact_sha256": sha256_text(body),
        })
    return summaries


def count_verse_lines(div):
    return sum(local(element.tag) == "l" for element in visible_descendants(div))


def verify_legacy(units):
    legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
    if legacy.get("p") != 25 or len(legacy.get("segs", [])) != 11:
        raise SystemExit("P25 legacy JSON shape differs")
    legacy_by_volume = {segment["v"]: segment for segment in legacy["segs"]}
    canonical_by_volume = {
        volume: "".join(unit["compact"] for unit in units if unit["volume"] == volume)
        for volume in EXPECTED["volumes"]
    }
    heading = re.compile(
        r"^(?:大方廣佛華嚴經卷(?:第)?[一二三四五六七八九十]+)?"
        r"【十迴向品第二十五之[一二三四五六七八九十]+】"
    )
    for volume, canonical in canonical_by_volume.items():
        observed = compact("".join(legacy_by_volume[volume]["paras"]))
        observed = heading.sub("", observed, count=1)
        if observed != canonical:
            raise SystemExit(f"P25 legacy volume {volume} body differs from XML")
    joined = "".join(paragraph for segment in legacy["segs"] for paragraph in segment["paras"])
    return {
        "path": LEGACY_PATH.relative_to(ROOT).as_posix(),
        "segments": len(legacy["segs"]),
        "paras": sum(len(segment["paras"]) for segment in legacy["segs"]),
        "raw_chars": len(joined),
        "compact_chars": len(compact(joined)),
        "cjk": len(han_text(joined)),
        "bmp_cjk": sum(0x3400 <= ord(char) <= 0x9FFF for char in joined),
        "editorial_cjk": len(han_text(joined)) - EXPECTED["cjk"],
        "joined_sha256": sha256_text(joined),
        "compact_sha256": sha256_text(compact(joined)),
        "heading_rule": "remove one leading volume title and one bracketed editorial chapter heading per segment",
        "body_matches_canonical_by_volume": True,
    }


def baseline_article():
    value = subprocess.check_output(["git", "show", f"{BASELINE_COMMIT}:{ARTICLE_REL}"], cwd=ROOT)
    if sha256_bytes(value) != EXPECTED_GAP["article_sha256"]:
        raise SystemExit("P25 baseline article SHA-256 differs")
    return value.decode("utf-8")


def retained_quote(text, start_heading, end_heading):
    section = text.split(start_heading, 1)[1].split(end_heading, 1)[0]
    lines = []
    started = False
    for line in section.splitlines():
        if not started:
            if not line.startswith("> "):
                continue
            started = True
        if line.startswith("#") or (line.startswith("**") and not line.startswith("> ")):
            break
        if line.startswith("> **"):
            break
        if not line.strip():
            continue
        if line in EDITORIAL_BRIDGE_LINES:
            continue
        value = line[2:] if line.startswith("> ") else line
        if "……（" in value:
            value = value.split("……（", 1)[0]
            lines.append(value)
            break
        lines.append(value)
    if not lines:
        raise SystemExit("P25 baseline quote extraction is empty")
    return compact("".join(lines))


def opening_quote(text, heading):
    section = text.split(heading, 1)[1]
    for line in section.splitlines():
        if line.startswith("> "):
            return compact(line[2:])
    raise SystemExit("P25 opening quote missing")


def verify_gap(units, canonical_compact, canonical_cjk):
    text = baseline_article()
    left = retained_quote(
        text,
        "### 2.2a 回向①②全引",
        "### 2.3a 回向③④⑤全引",
    )
    right = opening_quote(text, "### 2.3a 回向③④⑤全引")
    left_cjk = han_text(left)
    right_cjk = han_text(right)
    left_start = canonical_cjk.find(left_cjk)
    right_start = canonical_cjk.find(right_cjk)
    if left_start < 0 or canonical_cjk.find(left_cjk, left_start + 1) >= 0:
        raise SystemExit("P25 retained left quote is missing or non-unique")
    if right_start < 0 or canonical_cjk.find(right_cjk, right_start + 1) >= 0:
        raise SystemExit("P25 restored right quote is missing or non-unique")
    left_end = left_start + len(left_cjk)
    if not left_cjk.endswith("知諸佛"):
        raise SystemExit("P25 retained left quote boundary differs")
    anchor = "佛興難可值故"
    right_anchor = "佛子云何為菩薩摩訶薩等一切佛迴向"
    if canonical_cjk.count(anchor) != 1 or canonical_cjk.count(right_anchor) != 1:
        raise SystemExit("P25 gap anchors are not unique")
    anchor_start = canonical_cjk.index(anchor)
    right_anchor_start = canonical_cjk.index(right_anchor)
    if right_cjk[:1] != "云" or canonical_cjk[right_start - 2:right_start] != "佛子":
        raise SystemExit("P25 right quote omits a different canonical prefix")
    historical_bracket = right_anchor_start - anchor_start
    omitted_cjk = canonical_cjk[left_end:right_start]
    cjk_positions = [index for index, char in enumerate(canonical_compact) if is_han(char)]
    omitted_compact_start = cjk_positions[left_end]
    omitted_compact_end = cjk_positions[right_start]
    omitted_compact = canonical_compact[omitted_compact_start:omitted_compact_end]
    if len(han_text(omitted_compact)) != len(omitted_cjk):
        raise SystemExit("P25 omitted CJK and compact boundaries differ")

    omitted_units = []
    cursor = 0
    for unit in units:
        finish = cursor + len(unit["compact"])
        overlap_start = max(cursor, omitted_compact_start)
        overlap_end = min(finish, omitted_compact_end)
        if overlap_start < overlap_end:
            omitted_units.append({
                "unit_no": unit["no"],
                "kind": unit["kind"],
                "volume": unit["volume"],
                "xml_id": unit["xml_id"],
                "unit_compact_start": cursor,
                "unit_compact_end": finish,
                "omitted_compact_start": overlap_start,
                "omitted_compact_end": overlap_end,
                "omitted_compact_chars": overlap_end - overlap_start,
            })
        cursor = finish

    observed = {
        "article_sha256": EXPECTED_GAP["article_sha256"],
        "historical_bracket_cjk": historical_bracket,
        "exact_omitted_cjk": len(omitted_cjk),
        "omitted_compact_chars": len(omitted_compact),
        "omitted_cjk_sha256": sha256_text(omitted_cjk),
        "omitted_compact_sha256": sha256_text(omitted_compact),
    }
    if observed != EXPECTED_GAP:
        raise SystemExit(f"P25 gap control differs: {observed}")
    return {
        "baseline_commit": BASELINE_COMMIT,
        "article_path": ARTICLE_REL,
        "article_sha256": observed["article_sha256"],
        "left_heading": "### 2.2a 回向①②全引",
        "right_heading": "### 2.3a 回向③④⑤全引",
        "left_quote_compact_chars": len(left),
        "left_quote_cjk": len(left_cjk),
        "left_quote_sha256": sha256_text(left),
        "excluded_editorial_lines": sorted(EDITORIAL_BRIDGE_LINES),
        "right_quote_compact_chars": len(right),
        "right_quote_cjk": len(right_cjk),
        "right_quote_sha256": sha256_text(right),
        "retained_suffix": "知諸佛",
        "retained_suffix_cjk_start": left_end - 3,
        "retained_suffix_cjk_end": left_end,
        "historical_left_anchor": anchor,
        "historical_left_anchor_cjk_start": anchor_start,
        "historical_right_anchor": right_anchor,
        "historical_right_anchor_cjk_start": right_anchor_start,
        "actual_right_quote_cjk_start": right_start,
        "right_anchor_prefix_absent_from_article": "佛子",
        "right_anchor_prefix_cjk": 2,
        "historical_bracket_cjk": historical_bracket,
        "exact_omitted_cjk_start": left_end,
        "exact_omitted_cjk_end": right_start,
        "exact_omitted_cjk": len(omitted_cjk),
        "exact_omitted_compact_start": omitted_compact_start,
        "exact_omitted_compact_end": omitted_compact_end,
        "exact_omitted_compact_chars": len(omitted_compact),
        "omitted_cjk_sha256": observed["omitted_cjk_sha256"],
        "omitted_compact_sha256": observed["omitted_compact_sha256"],
        "historical_bracket_minus_exact": historical_bracket - len(omitted_cjk),
        "historical_bracket_retained_chars": 1,
        "boundary_reconciliation": "历史括号1,497＝实际缺字1,498＋左锚中已保留的「佛」1－右锚中文章未恢复的「佛子」2。",
        "omitted_units": omitted_units,
        "verification": "左右引文均为canonical CJK序列的唯一连续子串；缺窗按左引文保留末端与右引文实际恢复起点精确计算",
    }


def compact_slice(text, start, end):
    result = []
    cursor = 0
    for char in text:
        if char.isspace():
            if result and cursor < end:
                result.append(char)
            continue
        if start <= cursor < end:
            result.append(char)
        cursor += 1
    return "".join(result).strip()


def omitted_raw(units, canonical_compact, canonical_cjk):
    text = baseline_article()
    left = retained_quote(text, "### 2.2a 回向①②全引", "### 2.3a 回向③④⑤全引")
    right = opening_quote(text, "### 2.3a 回向③④⑤全引")
    left_cjk = han_text(left)
    right_cjk = han_text(right)
    left_end = canonical_cjk.index(left_cjk) + len(left_cjk)
    right_start = canonical_cjk.index(right_cjk)
    cjk_positions = [index for index, char in enumerate(canonical_compact) if is_han(char)]
    omitted_start = cjk_positions[left_end]
    omitted_end = cjk_positions[right_start]
    parts = []
    cursor = 0
    for unit in units:
        finish = cursor + len(unit["compact"])
        start = max(cursor, omitted_start)
        end = min(finish, omitted_end)
        if start < end:
            parts.append(compact_slice(unit["text"], start - cursor, end - cursor))
        cursor = finish
    raw = "\n\n".join(parts)
    prefix = "有所作得究竟故，知諸佛"
    prefix_start = cjk_positions[left_end - len(han_text(prefix))]
    if compact(prefix + raw) != canonical_compact[prefix_start:omitted_end]:
        raise SystemExit("P25 repair text does not reproduce the canonical gap")
    if sha256_text(compact(raw)) != EXPECTED_GAP["omitted_compact_sha256"]:
        raise SystemExit("P25 repair text compact SHA-256 differs")
    return prefix + raw


def apply_repair(units, canonical_compact, canonical_cjk):
    source = ARTICLE_PATH.read_bytes()
    if sha256_bytes(source) != EXPECTED_GAP["article_sha256"]:
        raise SystemExit("P25 article is not at the verified pre-repair baseline")
    text = source.decode("utf-8")
    placeholder = "有所作得究竟故，知諸佛……（回向①②余文待 L.264 全引）"
    if text.count(placeholder) != 1:
        raise SystemExit("P25 repair placeholder is missing or non-unique")
    repaired = text.replace(placeholder, omitted_raw(units, canonical_compact, canonical_cjk), 1)
    lines = repaired.splitlines()
    duplicates = {}
    for index, line in enumerate(lines):
        if len(line) >= 180:
            duplicates.setdefault(line, []).append(index)
    groups = [(line, positions) for line, positions in duplicates.items() if len(positions) == 2]
    if len(groups) != 6:
        raise SystemExit(f"P25 expected six duplicate long-line groups, observed {len(groups)}")
    for _, positions in sorted(groups, key=lambda item: item[1][0], reverse=True):
        start = positions[0]
        end = start + 1
        while end < len(lines) and not lines[end].strip():
            end += 1
        del lines[start:end]
    repaired = "\n".join(lines) + "\n"
    if placeholder in repaired:
        raise SystemExit("P25 repair placeholder remains")
    for line, positions in duplicates.items():
        if repaired.splitlines().count(line) != 1:
            raise SystemExit("P25 duplicate long line was not reduced to one occurrence")
    with ARTICLE_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(repaired)
    print(f"P25 article repaired: {sha256_text(repaired)}")


POSTREPAIR_PATH = ROOT / "data/research/l539_p25_postrepair_verification.json"
VOLUME_FURNITURE = re.compile(
    r"^(?:大方廣佛華嚴經卷(?:第)?[一二三四五六七八九十]+)?"
    r"(?:【十迴向品第二十五之[一二三四五六七八九十]+】)?"
    r"(?:之二十迴向品第二十五之二)?"
)


def verify_restored_passage(text, canonical_compact):
    prefix = "有所作得究竟故，知諸佛"
    right_marker = "> 云何為菩薩摩訶薩等一切佛迴向？「佛"
    if text.count(prefix) != 1 or text.count(right_marker) != 1:
        raise SystemExit("P25 restored passage anchors are missing or non-unique")
    start = text.index(prefix)
    end = text.index(right_marker, start) + len(right_marker)
    parts = []
    for index, line in enumerate(text[start:end].splitlines()):
        value = line.strip()
        if index == 0:
            value = value[value.index(prefix):]
        if value.startswith("> "):
            value = value[2:]
        value = value.strip()
        if not value or value.startswith(("**", "#", "〔", "[", "<!--", ">")):
            continue
        if han_text(value):
            parts.append(value)
    observed = compact("".join(parts))
    prefix_compact = compact(prefix)
    right_compact = compact(right_marker[2:])
    if canonical_compact.count(prefix_compact) != 1 or canonical_compact.count(right_compact) != 1:
        raise SystemExit("P25 restored passage canonical anchors are not unique")
    prefix_start = canonical_compact.index(prefix_compact)
    omitted_start = prefix_start + len(prefix_compact)
    right_start = canonical_compact.index(right_compact, omitted_start)
    expected = canonical_compact[prefix_start:right_start + len(right_compact)]
    if observed != expected:
        raise SystemExit(
            "P25 restored passage differs from canonical: "
            f"observed {len(observed)}, expected {len(expected)}"
        )
    omitted = observed[len(prefix_compact):-len(right_compact)]
    if len(omitted) != EXPECTED_GAP["omitted_compact_chars"]:
        raise SystemExit("P25 restored omission length differs")
    if sha256_text(omitted) != EXPECTED_GAP["omitted_compact_sha256"]:
        raise SystemExit("P25 restored omission compact SHA-256 differs")
    if sha256_text(han_text(omitted)) != EXPECTED_GAP["omitted_cjk_sha256"]:
        raise SystemExit("P25 restored omission CJK SHA-256 differs")
    return {
        "prefix": prefix,
        "right_marker": right_marker,
        "prefix_compact_start": prefix_start,
        "omitted_compact_start": omitted_start,
        "omitted_compact_end": right_start,
        "omitted_compact_chars": len(omitted),
        "omitted_cjk": len(han_text(omitted)),
        "omitted_compact_sha256": sha256_text(omitted),
        "omitted_cjk_sha256": sha256_text(han_text(omitted)),
        "joined_window_compact_chars": len(observed),
        "joined_window_compact_sha256": sha256_text(observed),
        "canonical_match": True,
    }


def quote_candidates(section):
    candidates = []
    for line_no, line in enumerate(section.splitlines(), 1):
        value = line.strip()
        if not value or value.startswith(("#", "<!--", "|", "<")):
            continue
        if value.startswith("> "):
            value = value[2:]
        value = value.strip()
        if not value or value.startswith(("**", "〔", "[", ">")):
            continue
        if not han_text(value):
            continue
        value = VOLUME_FURNITURE.sub("", value)
        value = re.sub(r"[`*_]", "", value)
        candidate = compact(value)
        if candidate:
            candidates.append({"section_line": line_no, "text": candidate})
    return candidates


def ordered_coverage(canonical_compact, candidates):
    position = 0
    gaps = []
    matched = 0
    skipped = []
    first_used = None
    for candidate in candidates:
        value = candidate["text"]
        occurrences = []
        found = canonical_compact.find(value)
        while found >= 0:
            occurrences.append(found)
            found = canonical_compact.find(value, found + 1)
        if not occurrences:
            skipped.append({
                "section_line": candidate["section_line"],
                "chars": len(value),
                "preview": value[:80],
            })
            continue
        overlaps = [start for start in occurrences if start <= position < start + len(value)]
        if overlaps:
            start = max(overlaps, key=lambda item: item + len(value))
        else:
            future = [start for start in occurrences if start >= position]
            if not future:
                skipped.append({
                    "section_line": candidate["section_line"],
                    "chars": len(value),
                    "preview": value[:80],
                })
                continue
            start = future[0]
            if start > position:
                gaps.append({
                    "start": position,
                    "end": start,
                    "chars": start - position,
                    "section_line": candidate["section_line"],
                    "preview": canonical_compact[position:position + 80],
                })
        if first_used is None:
            first_used = {
                "section_line": candidate["section_line"],
                "canonical_start": start,
                "chars": len(value),
            }
        position = max(position, start + len(value))
        matched += 1
    return {
        "canonical_compact_chars": len(canonical_compact),
        "candidate_lines": len(candidates),
        "matched_lines": matched,
        "skipped_lines": len(skipped),
        "skipped_examples": skipped[:20],
        "first_used": first_used,
        "end_position": position,
        "covered_compact_chars": position,
        "coverage": position / len(canonical_compact),
        "gaps": gaps,
        "gap_chars": sum(gap["chars"] for gap in gaps),
        "minimum_candidate_chars": min((len(item["text"]) for item in candidates), default=0),
        "rule": "§二内全部含汉字候选行先去卷家具与Markdown标记；不设最短长度；按文章顺序取与当前位置重叠或紧随其后的canonical唯一/重复出现，形成无跳跃覆盖链。",
    }


def verify_chinese_context_window(text, units):
    start_marker = "**汉译上下文窗**（CBETA T10n0279 XML P01 全段·385 CJK）："
    end_marker = "> **EN corresponding · Chinese context window.**"
    if text.count(start_marker) != 1 or text.count(end_marker) != 1:
        raise SystemExit("P25 Chinese context window markers are missing or non-unique")
    window = text.split(start_marker, 1)[1].split(end_marker, 1)[0]
    parts = []
    for line in window.splitlines():
        value = line.strip()
        if value.startswith("> "):
            value = value[2:]
        if value == ">":
            continue
        if value:
            parts.append(value)
    observed = compact("".join(parts))
    expected = units[0]["compact"]
    if observed != expected:
        raise SystemExit("P25 Chinese P01 context window differs from XML unit 1")
    return {
        "xml_unit": 1,
        "xml_id": units[0]["xml_id"],
        "compact_chars": len(observed),
        "cjk": len(han_text(observed)),
        "compact_sha256": sha256_text(observed),
        "canonical_match": True,
    }


def verify_postrepair(units, canonical_compact):
    text = ARTICLE_PATH.read_text(encoding="utf-8")
    if "……（回向①②余文待 L.264 全引）" in text:
        raise SystemExit("P25 omission placeholder remains")
    restored = verify_restored_passage(text, canonical_compact)
    context = verify_chinese_context_window(text, units)
    if text.count("## 二、") != 1 or text.count("## 三、") != 1:
        raise SystemExit("P25 section-two boundaries are missing or non-unique")
    section = text.split("## 二、", 1)[1].split("## 三、", 1)[0]
    coverage = ordered_coverage(canonical_compact, quote_candidates(section))
    if coverage["gaps"] or coverage["end_position"] != len(canonical_compact):
        raise SystemExit(f"P25 post-repair coverage is incomplete: {coverage['gaps'][:3]}")
    duplicates = {}
    for line_no, line in enumerate(text.splitlines(), 1):
        if len(line) >= 180:
            duplicates.setdefault(line, []).append(line_no)
    duplicate_groups = [
        {"lines": lines, "chars": len(line), "preview": line[:80]}
        for line, lines in duplicates.items()
        if len(lines) > 1
    ]
    if duplicate_groups:
        raise SystemExit(f"P25 duplicate long lines remain: {duplicate_groups}")
    return {
        "id": "l539_p25_postrepair_verification",
        "batch": "L.539",
        "date": "2026-11-29",
        "status": "postrepair_canonical_coverage_verified",
        "source_verified": True,
        "article_modified": True,
        "article_path": ARTICLE_REL,
        "article_bytes": len(ARTICLE_PATH.read_bytes()),
        "article_sha256": sha256_text(text),
        "canonical_compact_chars": len(canonical_compact),
        "canonical_compact_sha256": sha256_text(canonical_compact),
        "restored_passage": restored,
        "chinese_context_window": context,
        "coverage": coverage,
        "duplicate_long_line_groups": duplicate_groups,
        "tibetan_semantic_alignment_verified": False,
        "scope_limit": "只验证补文后canonical有序覆盖、缺窗哈希、P01汉译窗与长行重复；不证明藏汉语义、注疏归属或全篇翻译质量。",
        "generator": "scripts/l539_p25_canonical.py",
    }


def build_document():
    source_bytes = XML_PATH.read_bytes()
    if len(source_bytes) != 4579678 or sha256_bytes(source_bytes) != "9d3de2c63a3eca5665352d12fb3a291e99a898cf470e1c0c71491731aa998d07":
        raise SystemExit("P25 XML source bytes or SHA-256 differ")
    root = ET.fromstring(source_bytes)
    div = locate_pin(root, 25)
    units = extract_units(root)
    joined = "".join(unit["text"] for unit in units)
    canonical_compact = compact(joined)
    canonical_cjk = han_text(canonical_compact)
    p_cjk = sum(unit["cjk"] for unit in units if unit["kind"] == "p")
    lg_cjk = sum(unit["cjk"] for unit in units if unit["kind"] == "lg")
    extension_b = {
        char: canonical_cjk.count(char)
        for char in sorted(set(canonical_cjk))
        if 0x20000 <= ord(char) <= 0x2FA1F
    }
    control = {
        "xml_mulu_line": 11501,
        "volumes": EXPECTED["volumes"],
        "units": len(units),
        "paragraphs": sum(unit["kind"] == "p" for unit in units),
        "lg": sum(unit["kind"] == "lg" for unit in units),
        "l": count_verse_lines(div),
        "p_cjk": p_cjk,
        "lg_cjk": lg_cjk,
        "cjk": len(canonical_cjk),
        "bmp_cjk": sum(0x3400 <= ord(char) <= 0x9FFF for char in canonical_cjk),
        "joined_chars": len(joined),
        "joined_sha256": sha256_text(joined),
        "compact_chars": len(canonical_compact),
        "compact_sha256": sha256_text(canonical_compact),
        "cjk_sha256": sha256_text(canonical_cjk),
    }
    for key, expected in EXPECTED.items():
        if control[key] != expected:
            raise SystemExit(f"P25 {key}: expected {expected}, observed {control[key]}")
    if extension_b != {"𢔌": 3, "𦟛": 2}:
        raise SystemExit("P25 Extension-B character counts differ")
    legacy = verify_legacy(units)
    gap = verify_gap(units, canonical_compact, canonical_cjk)
    return {
        "id": "l539_p25_canonical_control",
        "batch": "L.539",
        "date": "2026-11-29",
        "status": "canonical_control_verified_gap_reproduced",
        "source_verified": True,
        "article_modified": False,
        "source": {
            "path": XML_PATH.relative_to(ROOT).as_posix(),
            "bytes": len(source_bytes),
            "sha256": sha256_bytes(source_bytes),
            "pin": 'div type="pin" with mulu n="25" type="品"',
        },
        "extraction": {
            "atomic_units": "non-empty p and lg in XML document order",
            "skip_nodes": ["anchor", "app", "mulu", "note", "pb", "rdg"],
            "preserve_skipped_node_tails": True,
            "excluded_editorial_structures": ["byline", "head", "jhead", "juan", "title"],
            "paragraph_text": "inner text stripped at unit boundaries; internal whitespace retained",
            "compact": "all whitespace removed from the joined atomic-unit sequence",
            "cjk": "CJK Unified Ideographs Extension A/B and supplementary extensions; compatibility ideographs excluded",
            "bmp_cjk": "U+3400–U+4DBF and U+4E00–U+9FFF only",
        },
        "canonical": control,
        "extension_b_counts": extension_b,
        "count_reconciliation": {
            "bmp_plus_extension_b": control["bmp_cjk"] + sum(extension_b.values()),
            "historical_75223": "66,767 p + 8,456 lg; includes five Extension-B characters",
            "bmp_only_75218": "66,762 p + 8,456 lg; excludes the same five characters",
        },
        "volumes": summarize_volumes(units),
        "legacy_sutra_data": legacy,
        "audit_gap": gap,
        "scope_limit": "控制序列只验证P25底本与2026-11-29补文前文章缺窗；不代表全品文章覆盖、藏汉语义或注疏归属已经认证。",
        "generator": "scripts/l539_p25_canonical.py",
    }


def main():
    parser = argparse.ArgumentParser(description="Build/check P25 canonical and omission controls")
    parser.add_argument("--write", action="store_true", help="write generated control JSON")
    parser.add_argument("--repair", action="store_true", help="restore the verified gap and remove six duplicate openings")
    parser.add_argument("--verify-repair", action="store_true", help="verify the repaired article against canonical coverage")
    parser.add_argument("--write-postrepair", action="store_true", help="write the post-repair verification JSON")
    args = parser.parse_args()
    document = build_document()
    if args.repair:
        units = extract_units(ET.parse(XML_PATH).getroot())
        canonical_compact = compact("".join(unit["text"] for unit in units))
        apply_repair(units, canonical_compact, han_text(canonical_compact))
        return
    rendered = json.dumps(document, ensure_ascii=False, indent=1) + "\n"
    if args.write:
        OUT_PATH.write_text(rendered, encoding="utf-8")
        print(f"WROTE {OUT_PATH.relative_to(ROOT)}")
    else:
        if not OUT_PATH.exists():
            raise SystemExit(f"Missing {OUT_PATH.relative_to(ROOT)}; run with --write")
        if OUT_PATH.read_text(encoding="utf-8") != rendered:
            raise SystemExit(f"Generated control differs from {OUT_PATH.relative_to(ROOT)}")
    canonical = document["canonical"]
    gap = document["audit_gap"]
    print(
        f"P25 canonical OK: {canonical['paragraphs']}p/{canonical['lg']}lg/"
        f"{canonical['l']}l, {canonical['cjk']} CJK, vols 23–33, "
        f"compact {canonical['compact_chars']}"
    )
    print(
        f"P25 omission OK: exact {gap['exact_omitted_cjk']} CJK/"
        f"{gap['exact_omitted_compact_chars']} compact chars; "
        f"historical bracket {gap['historical_bracket_cjk']} reconciles as "
        f"{gap['exact_omitted_cjk']} + 1 retained - 2 absent right-prefix chars"
    )
    if args.verify_repair or args.write_postrepair:
        units = extract_units(ET.parse(XML_PATH).getroot())
        canonical_compact = compact("".join(unit["text"] for unit in units))
        postrepair = verify_postrepair(units, canonical_compact)
        rendered_postrepair = json.dumps(postrepair, ensure_ascii=False, indent=1) + "\n"
        if args.write_postrepair:
            POSTREPAIR_PATH.write_text(rendered_postrepair, encoding="utf-8")
            print(f"WROTE {POSTREPAIR_PATH.relative_to(ROOT)}")
        elif POSTREPAIR_PATH.exists() and POSTREPAIR_PATH.read_text(encoding="utf-8") != rendered_postrepair:
            raise SystemExit(f"Generated post-repair control differs from {POSTREPAIR_PATH.relative_to(ROOT)}")
        coverage = postrepair["coverage"]
        restored = postrepair["restored_passage"]
        print(
            "P25 post-repair OK: "
            f"{coverage['covered_compact_chars']}/{coverage['canonical_compact_chars']} "
            f"compact chars, {coverage['matched_lines']} ordered matches, "
            f"{coverage['gap_chars']} gap chars; restored "
            f"{restored['omitted_cjk']} CJK/{restored['omitted_compact_chars']} compact; "
            f"duplicate long-line groups {len(postrepair['duplicate_long_line_groups'])}"
        )


if __name__ == "__main__":
    main()
