import argparse
import hashlib
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

from l539_canonical_controls import inner_text, local, locate_pin, visible_descendants

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
XML80_PATH = ROOT / "data/references/cbeta/T10n0279.xml"
XML60_PATH = ROOT / "data/references/cbeta/T09n0278.xml"
XML_SHUA_PATH = ROOT / "data/references/cbeta/T35n1735.xml"
TXT_SHUA_PATH = ROOT / "data/references/cbeta_txt/T1735_澄观_华严经疏.txt"
LEGACY_PATH = ROOT / "web/demo/data/sutra/c80/p012.json"
TXT60_J6_PATH = ROOT / "data/references/cbeta_txt/T09n0278_juan6.txt"
TXT60_J7_PATH = ROOT / "data/references/cbeta_txt/T09n0278_juan7.txt"
LECTURE_PATH = ROOT / "docs/huayanhai/华严云海/浩瀚华严海/八十华严之12品贤首品/华严经贤首品导读_1.txt"
ARTICLE_PATH = ROOT / "docs/经学文献/华严经细读/第二会_普光明殿_差别因果周/华严经细读_第十二部_贤首品.md"
REGISTRY_PATH = ROOT / "data/translation/standalone_articles.yaml"
CHAPTERS_PATH = ROOT / "data/catalog/chapters.yaml"
HTML_PATH = ROOT / "web/demo/articles/huayan-xianshou-pin.html"
CONTROL_PATH = ROOT / "data/research/l539_p12_canonical_control.json"
BASELINE_ARTICLE_SHA256 = "d182319eb2412cecf6e0acf5abf712d161159bba49104bdb6c741e38450d5133"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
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
    "xml80_full": (11694, 10228, 10229, "7751077db26d046fdae73fd041b845a8aa206a312a47f0a3b10f5ef16c988cca"),
    "xml80_net": (11610, 10144, 10145, "58bfd0c5ec3fc9babaec84d448d8d8dee3849a341671efe8d2bb2b3331c76fc8"),
    "xml80_lines": (11483, 10037, 10038, "09ebb62bb44ba934b9a3f48c2adcf5c1412df2e0102d10b3e47d5755fe350001"),
    "legacy80": (11641, 10171, 10172, "7167c1fb1fd9bd79fcf5208ef86110ec1af88247b68ecfdc7d75212548fe027e"),
    "xml60_net": (11608, 10134, 10134, "fc501effe633bbc7ec0b431b801abf998162432dd60ec4a9a70d8b26c0f360fc"),
    "xml60_full": (11665, 10191, 10191, "6ffcef6f8ad05b119a60bb66f63235e0e399ab633fa1f7aeb430884b5c231c3b"),
    "flat60": (11633, 10159, 10159, "b5b17e9c33da5d06c76e3993e0708f35085fa0457a1fffebc7d433353eedd87e"),
    "xml60_lines": (11586, 10114, 10114, "4414a308cda9810c993e349ad8c0d25467fd60d4b93c01145d1e3cf1b020e98e"),
}
GATE_SPECS = (
    ("海印", 135, 146, "或有剎土無有佛"),
    ("華嚴", 147, 151, "嚴淨不可思議剎"),
    ("因陀羅網", 152, 159, "一微塵中"),
    ("手出廣供", 160, 195, "若欲供養一切佛"),
    ("現諸法門", 196, 211, "菩薩住"),
    ("四攝", 212, 245, "有妙三昧名隨樂"),
    ("俯同世間", 246, 279, "雅思淵才文中王"),
    ("毛光", 280, 459, "「有勝三昧名安樂"),
    ("主伴", 460, 471, "有勝三昧能出現"),
    ("寂用", 472, 540, "有勝三昧名方網"),
    ("喻況", 541, 698, "一切如來咸共說"),
    ("校量", 699, 716, "第一智慧廣大慧"),
)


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


def normalized_han(text):
    result = []
    for char in text:
        decomposed = unicodedata.normalize("NFKD", char)
        normalized = decomposed[0] if decomposed else char
        if "\u4e00" <= normalized <= "\u9fff":
            result.append(normalized)
    return "".join(result)


def bmp_han(text):
    return "".join(char for char in text if "\u4e00" <= char <= "\u9fff")


def metrics(text):
    value = compact(text)
    return {
        "compact_chars": len(value),
        "bmp_cjk": sum(0x3400 <= ord(char) <= 0x9FFF for char in value),
        "unicode_han": len(han_text(value)),
        "compact_sha256": sha256_text(value),
        "cjk_sha256": sha256_text(han_text(value)),
    }


def source_record(path):
    raw = path.read_bytes()
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "bytes": len(raw),
        "sha256": sha256_bytes(raw),
    }


def root_window_text(root):
    parts = []

    def walk(element):
        tag = local(element.tag)
        if tag in {"note", "rdg", "mulu", "pb", "anchor", "app"}:
            return
        if tag == "lb":
            parts.append(" ")
        if element.text:
            parts.append(element.text)
        for child in element:
            walk(child)
            if child.tail:
                parts.append(child.tail)

    walk(root)
    return "".join(parts)


def extract_net(root, pin, initial_volume):
    div = locate_pin(root, pin)
    volume = initial_volume
    units = []
    for element in visible_descendants(div):
        tag = local(element.tag)
        if tag == "milestone" and element.attrib.get("unit") == "juan":
            volume = int(element.attrib["n"])
        elif tag in {"p", "lg"}:
            text = inner_text(element).strip()
            if not text:
                raise SystemExit(f"P{pin} contains an empty canonical unit")
            units.append({
                "no": len(units) + 1,
                "kind": tag,
                "volume": volume,
                "xml_id": element.attrib.get(XML_ID),
                "text": text,
                "compact": compact(text),
                "unicode_han": len(han_text(text)),
                "l": sum(local(child.tag) == "l" for child in element.iter()),
            })
    return units


def summarize_net(units):
    text = "".join(unit["compact"] for unit in units)
    result = metrics(text)
    result.update({
        "units": len(units),
        "paragraphs": sum(unit["kind"] == "p" for unit in units),
        "lg": sum(unit["kind"] == "lg" for unit in units),
        "l": sum(unit["l"] for unit in units),
        "p_unicode_han": sum(unit["unicode_han"] for unit in units if unit["kind"] == "p"),
        "lg_unicode_han": sum(unit["unicode_han"] for unit in units if unit["kind"] == "lg"),
        "lg_l_counts": [unit["l"] for unit in units if unit["kind"] == "lg"],
    })
    return result


def verify_metrics(label, text):
    observed = metrics(text)
    expected = EXPECTED[label]
    actual = (
        observed["compact_chars"], observed["bmp_cjk"],
        observed["unicode_han"], observed["compact_sha256"],
    )
    if actual != expected:
        raise SystemExit(f"{label} control differs: {actual} != {expected}")
    return observed


def reconstruct_article(article, expected_full):
    section = article.split("### 2.7′", 1)[1].split("\n## 三　", 1)[0]
    parts = []
    numbered = []
    for line in section.splitlines():
        if not line.startswith("> "):
            continue
        value = line[2:]
        if value.startswith("**"):
            continue
        match = re.match(r"^(\d{3})｜(.*)$", value)
        if match:
            numbered.append(int(match.group(1)))
            parts.append(match.group(2))
        elif value.startswith("賢首品第十二之一〔"):
            parts.append("賢首品第十二之一")
        elif value.strip():
            parts.append(value)
    reconstructed = compact("".join(parts))
    if numbered != list(range(717)):
        raise SystemExit("P12 article verse numbering is not L000–L716")
    if reconstructed != expected_full:
        raise SystemExit("P12 §2.7′ reconstruction differs from the XML full window")
    return {
        "numbered_rows": len(numbered),
        "first_row": numbered[0],
        "last_row": numbered[-1],
        **verify_metrics("xml80_full", reconstructed),
        "matches_xml_full_window": True,
    }


def strip_editorial(text):
    text = text.replace("**", "")
    text = re.sub(r"〔[^〕]*〕", "", text)
    while re.search(r"（[^（）]*）", text):
        text = re.sub(r"（[^（）]*）", "", text)
    return text


def audit_analysis_quotes(article, source_han):
    section = article.split("## 二　全文逐段细读", 1)[1].split("### 2.7′", 1)[0]
    headings = list(re.finditer(r"(?m)^### (2\.[1-6])[^\n]*\n", section))
    results = []
    for index, heading in enumerate(headings):
        block = section[heading.end():headings[index + 1].start() if index + 1 < len(headings) else len(section)]
        fragments = []
        for line in block.splitlines():
            if not line.startswith("> "):
                continue
            value = strip_editorial(line[2:])
            for fragment in re.split(r"…{2,}|\.{3,}", value):
                candidate = han_text(fragment)
                if candidate and all(is_han(char) for char in candidate):
                    fragments.append(candidate)
        misses = [fragment for fragment in fragments if fragment not in source_han]
        if misses:
            raise SystemExit(f"P12 {heading.group(1)} has unmatched direct-quote candidates: {misses[:2]}")
        results.append({"section": heading.group(1), "fragments": len(fragments), "misses": 0})
    if sum(item["fragments"] for item in results) != 68:
        raise SystemExit("P12 analysis quote control no longer contains 68 fragments")
    return {
        "scope": "§2.1–§2.6 blockquote Han-only fragments after editorial and ellipsis removal",
        "fragments": 68,
        "misses": 0,
        "by_section": results,
        "limitation": "Source membership does not prove translation quality or every excerpt boundary.",
    }


def blockquote_between(article, start, end):
    section = article.split(start, 1)[1].split(end, 1)[0]
    return compact("".join(line[2:] if line.startswith("> ") else line for line in section.splitlines() if line.strip()))


def audit_shua(article, source_path):
    source_root = ET.parse(source_path).getroot()
    source_han = normalized_han(root_window_text(source_root))
    gate = blockquote_between(article, "**门目（疏文实录·至四釋文前）**：", "**释文**（疏文实录）：")
    explication = blockquote_between(article, "**释文**（疏文实录）：", "（……释文余段照录从略")
    gate_direct = bmp_han(re.sub(r"〔[^〕]*〕", "", gate))
    explication_direct = bmp_han(re.sub(r"〔[^〕]*〕", "", explication))
    gate_editorial_prefix = "賢首品" if gate_direct.startswith("賢首品賢首品第十二") else None
    gate_clean = gate_direct.removeprefix(gate_editorial_prefix) if gate_editorial_prefix else gate_direct
    explication_clean = explication_direct.replace("已下第十五經", "")
    gate_pos = source_han.find(gate_clean)
    explication_pos = source_han.find(explication_clean)
    if gate_pos != 158827 or explication_pos != 159015:
        raise SystemExit(f"P12 T1735 cleaned anchors differ: {gate_pos}, {explication_pos}")
    xml = XML_SHUA_PATH.read_text(encoding="utf-8")
    return {
        "gate_han": len(gate_direct),
        "gate_cleaned_han": len(gate_clean),
        "gate_source_han_offset": gate_pos,
        "gate_direct_match": gate_direct in source_han,
        "gate_editorial_prefix": gate_editorial_prefix,
        "explication_han": len(explication_direct),
        "explication_cleaned_han": len(explication_clean),
        "explication_source_han_offset": explication_pos,
        "explication_direct_match": explication_direct in source_han,
        "inline_note_in_quote": "已下第十五經" in explication_direct,
        "inline_note_xml_occurrences": xml.count('<note place="inline">已下第十五經</note>'),
        "cleaned_quotes_match_source": True,
    }


def audit_lecture_claim(article, lecture_path):
    lines = lecture_path.read_text(encoding="utf-8").splitlines()
    source_line = lines[254]
    if "《六十华严》是“长养一切诸善根”" not in source_line:
        raise SystemExit("P12 Haiyun lecture source line differs")
    section = article.split("### 5.3″", 1)[1].split("### 5.4", 1)[0]
    paragraph = next(line for line in section.splitlines() if line.startswith("1. **信为道元与两译用字**"))
    return {
        "source_line": 255,
        "speaker_claim_present": True,
        "eighty_source": "長養一切諸善法",
        "sixty_source": "增長一切諸善法",
        "article_contains_speaker_error_marker": "⚖讲者之误" in paragraph,
        "article_treats_as_real_variant": "两译用字差" in paragraph and "⚖讲者之误" not in paragraph,
    }


def verify_gates(lines):
    gates = []
    previous_end = None
    for name, start, end, anchor in GATE_SPECS:
        if not lines[start].startswith(anchor):
            raise SystemExit(f"P12 gate {name} start anchor differs at L{start:03d}")
        count = end - start + 1
        if previous_end is not None and start != previous_end + 1:
            raise SystemExit(f"P12 gate chain has a gap or overlap at {name}")
        gates.append({
            "name": name,
            "start": start,
            "end": end,
            "lines": count,
            "slokas": count / 2,
            "start_text": lines[start],
        })
        previous_end = end
    if gates[9]["end"] != 540 or sum(gate["lines"] for gate in gates[:10]) != 406:
        raise SystemExit("P12 ten-gate chain does not close at L540 / 406 lines")
    return gates


def build_control():
    root80 = ET.parse(XML80_PATH).getroot()
    root60 = ET.parse(XML60_PATH).getroot()
    units80 = extract_net(root80, 12, 14)
    units60 = extract_net(root60, 8, 6)
    net80 = summarize_net(units80)
    net60 = summarize_net(units60)
    verify_metrics("xml80_net", "".join(unit["compact"] for unit in units80))
    verify_metrics("xml60_net", "".join(unit["compact"] for unit in units60))
    if net80["lg_l_counts"] != [2, 278, 437] or net60["lg_l_counts"] != [30, 288, 413]:
        raise SystemExit("P12 XML lg line counts differ")

    full80_raw = root_window_text(root80)
    anchors = [match.start() for match in re.finditer("賢首品第十二", full80_raw)]
    if anchors != [124463, 129634]:
        raise SystemExit(f"P12 raw title anchors differ: {anchors}")
    stop80 = full80_raw.find("昇須彌山頂品第十三", anchors[0])
    if stop80 != 137665:
        raise SystemExit(f"P12 raw stop anchor differs: {stop80}")
    window80_raw = full80_raw[anchors[0]:stop80]
    full80 = compact(window80_raw)
    verify_metrics("xml80_full", full80)
    raw_part2 = window80_raw.find("賢首品第十二之二")
    compact_part2 = full80.find("賢首品第十二之二")
    if (raw_part2, compact_part2) != (5171, 4577):
        raise SystemExit(f"P12 part-two coordinates differ: {raw_part2}, {compact_part2}")

    verse_units = [unit for unit in units80 if unit["kind"] == "lg"]
    lines80 = []
    for unit in verse_units:
        element = next(
            element for element in visible_descendants(locate_pin(root80, 12))
            if local(element.tag) == "lg" and element.attrib.get(XML_ID) == unit["xml_id"]
        )
        lines80.extend(compact(inner_text(child)) for child in element if local(child.tag) == "l")
    lines_text = "".join(lines80)
    verify_metrics("xml80_lines", lines_text)
    if len(lines80) != 717 or any(len(han_text(line)) != 14 for line in lines80):
        raise SystemExit("P12 verse lines are not 717 fourteen-Han lines")
    extension_b = [[index, char, f"U+{ord(char):05X}"] for index, line in enumerate(lines80) for char in line if is_han(char) and ord(char) > 0x9FFF]
    if extension_b != [[221, "𢔌", "U+2250C"]]:
        raise SystemExit(f"P12 Extension-B control differs: {extension_b}")

    legacy = json.loads(LEGACY_PATH.read_text(encoding="utf-8"))
    legacy_joined = "".join(paragraph for segment in legacy["segs"] for paragraph in segment["paras"])
    verify_metrics("legacy80", legacy_joined)
    if legacy.get("p") != 12 or [segment["v"] for segment in legacy["segs"]] != [14, 15]:
        raise SystemExit("P12 legacy shape differs")
    if [len(segment["paras"]) for segment in legacy["segs"]] != [36, 51]:
        raise SystemExit("P12 legacy paragraph counts differ")

    full60_raw = root_window_text(root60)
    start60 = full60_raw.find("賢首菩薩品第八")
    stop60 = full60_raw.find("佛昇須彌頂品第九", start60 + 1)
    if not 0 <= start60 < stop60:
        raise SystemExit("P12 sixty XML full-window anchors differ")
    full60 = compact(full60_raw[start60:stop60])
    verify_metrics("xml60_full", full60)
    lines60 = []
    for unit in [unit for unit in units60 if unit["kind"] == "lg"]:
        element = next(
            element for element in visible_descendants(locate_pin(root60, 8))
            if local(element.tag) == "lg" and element.attrib.get(XML_ID) == unit["xml_id"]
        )
        lines60.extend(compact(inner_text(child)) for child in element if local(child.tag) == "l")
    verify_metrics("xml60_lines", "".join(lines60))
    if len(lines60) != 731:
        raise SystemExit("P12 sixty XML verse-line count differs")

    j6 = TXT60_J6_PATH.read_text(encoding="utf-8")
    j7 = TXT60_J7_PATH.read_text(encoding="utf-8")
    s6 = j6.find("賢首菩薩品第八")
    t6 = j6.rfind("大方廣佛華嚴經卷第六")
    s7 = j7.find("賢首菩薩品第八")
    e7 = j7.find("佛昇須彌頂品第九")
    if not 0 <= s6 < t6 or not 0 <= s7 < e7:
        raise SystemExit("P12 sixty flat-window anchors differ")
    flat60 = j6[s6:t6] + j7[s7:e7]
    verify_metrics("flat60", flat60)
    flat_rows = [row.strip() for row in re.split(r"[\r\n]+", flat60) if row.strip()]
    if len(flat_rows) != 736 or not flat_rows[0].startswith("賢首菩薩品第八"):
        raise SystemExit("P12 sixty flat-row control differs")
    if (s6, t6, s7, e7) != (4212, 9536, 391, 7436):
        raise SystemExit("P12 sixty flat coordinates differ")

    article = ARTICLE_PATH.read_text(encoding="utf-8")
    article_reconstruction = reconstruct_article(article, full80)
    quote_audit = audit_analysis_quotes(article, han_text(full80))
    shua_audit = audit_shua(article, XML_SHUA_PATH)
    lecture_audit = audit_lecture_claim(article, LECTURE_PATH)
    gates = verify_gates(lines80)
    remainder_text = full80
    for unit in verse_units:
        remainder_text = remainder_text.replace(unit["compact"], "", 1)
    remainder80 = metrics(remainder_text)
    if remainder80["unicode_han"] != 191:
        raise SystemExit("P12 full-window editorial remainder differs")

    return {
        "id": "l539_p12_canonical_control",
        "batch": "L.539",
        "date": "2026-11-29",
        "status": "baseline_issues_open",
        "article_modified": sha256_bytes(ARTICLE_PATH.read_bytes()) != BASELINE_ARTICLE_SHA256,
        "sources": [source_record(path) for path in (XML80_PATH, XML60_PATH, XML_SHUA_PATH, TXT_SHUA_PATH, LEGACY_PATH, TXT60_J6_PATH, TXT60_J7_PATH, LECTURE_PATH)],
        "canonical80": {
            "net": net80,
            "full": verify_metrics("xml80_full", full80),
            "verse_lines": verify_metrics("xml80_lines", lines_text),
            "editorial_remainder": remainder80,
            "raw_title_anchors": anchors,
            "raw_stop_anchor": stop80,
            "part_two_raw_offset": raw_part2,
            "part_two_compact_offset": compact_part2,
            "part_one_compact_chars": compact_part2,
            "part_two_compact_chars": len(full80) - compact_part2,
            "extension_b": extension_b,
            "article_reconstruction": article_reconstruction,
            "legacy": {
                **verify_metrics("legacy80", legacy_joined),
                "segments": [segment["v"] for segment in legacy["segs"]],
                "paragraphs": [len(segment["paras"]) for segment in legacy["segs"]],
                "raw_chars": len(legacy_joined),
            },
        },
        "sixty": {
            "net": net60,
            "full": verify_metrics("xml60_full", full60),
            "verse_lines": verify_metrics("xml60_lines", "".join(lines60)),
            "flat": verify_metrics("flat60", flat60),
            "flat_rows": len(flat_rows),
            "flat_coordinates": {"juan6_start": s6, "juan6_end": t6, "juan7_start": s7, "juan7_end": e7},
            "full_minus_flat_compact": len(full60) - len(compact(flat60)),
            "full_minus_net_unicode_han": len(han_text(full60)) - net60["unicode_han"],
        },
        "analysis_quote_audit": quote_audit,
        "shua_quote_audit": shua_audit,
        "lecture_claim_audit": lecture_audit,
        "gate_ranges": gates,
        "article_baseline": {
            "path": ARTICLE_PATH.relative_to(ROOT).as_posix(),
            "bytes": ARTICLE_PATH.stat().st_size,
            "sha256": sha256_bytes(ARTICLE_PATH.read_bytes()),
            "lines": len(article.splitlines()),
            "unicode_han": len(han_text(article)),
            "h2": len(re.findall(r"(?m)^## ", article)),
            "h3": len(re.findall(r"(?m)^### ", article)),
            "en_corresponding_blocks": article.count("> **EN corresponding"),
        },
    }


def require_repaired(control):
    article = ARTICLE_PATH.read_text(encoding="utf-8")
    checks = {
        "english_part_number": "Part Twelve" in article and "Part H:" not in article,
        "t1735_gate_direct": control["shua_quote_audit"]["gate_direct_match"],
        "t1735_explication_direct": control["shua_quote_audit"]["explication_direct_match"],
        "t1735_inline_note_marked": "〔CBETA注：已下第十五經〕" in article,
        "lecture_error_marked": control["lecture_claim_audit"]["article_contains_speaker_error_marker"],
        "inline_heading_removed": not re.search(r"[^\n]### 5\.3′", article),
        "extension_b_correct": "U+2250C" in article and "U+224CC" not in article and "L221" in article,
        "verse_only_claim_removed": "通体偈颂" not in article,
        "section_ranges": all(value in article for value in ("L135–279", "L280–441", "L442–716")),
        "sixty_stop_anchor": "@7436" in article,
        "gate_svg": all(value in article for value in ("一·海印　12 行（6 颂）", "六·四攝　34 行（17 颂）", "七·俯同世間　34 行（17 颂）")),
        "article_revision_date": "2026-11-29" in article,
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise SystemExit(f"P12 repair checks failed: {', '.join(failed)}")
    control["repair_verification"] = checks
    control["status"] = "canonical_and_repair_verified"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-json", action="store_true")
    parser.add_argument("--require-repaired", action="store_true")
    args = parser.parse_args()
    control = build_control()
    if args.require_repaired:
        require_repaired(control)
    if args.write_json:
        CONTROL_PATH.write_text(json.dumps(control, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    elif CONTROL_PATH.exists():
        saved = json.loads(CONTROL_PATH.read_text(encoding="utf-8"))
        for key in ("sources", "canonical80", "sixty", "gate_ranges"):
            if saved.get(key) != control.get(key):
                raise SystemExit(f"P12 saved control differs in {key}")
    print(
        "P12 canonical OK · 80 net/full/lines=%d/%d/%d · 60 net/full/flat=%d/%d/%d · quotes=68/68 · gates=406"
        % (
            control["canonical80"]["net"]["compact_chars"],
            control["canonical80"]["full"]["compact_chars"],
            control["canonical80"]["verse_lines"]["compact_chars"],
            control["sixty"]["net"]["compact_chars"],
            control["sixty"]["full"]["compact_chars"],
            control["sixty"]["flat"]["compact_chars"],
        )
    )
    print("P12 article issues · T1735 direct=%s/%s · lecture_error_marked=%s" % (
        control["shua_quote_audit"]["gate_direct_match"],
        control["shua_quote_audit"]["explication_direct_match"],
        control["lecture_claim_audit"]["article_contains_speaker_error_marker"],
    ))


if __name__ == "__main__":
    main()
