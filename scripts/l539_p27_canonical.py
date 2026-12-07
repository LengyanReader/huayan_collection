import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/经学文献/华严经细读/第七会_普光明殿_等觉/华严经细读_第二十七部_十定品.md"
DATA = ROOT / "web/demo/data/sutra/c80/p027.json"
CONTROL = ROOT / "data/research/l539_canonical_controls.json"
TIBETAN_ALIGNMENT = ROOT / "data/alignment/tibetan_zhuhuju_b5.json"
START = "### 2.1 "
END = "## 三、"
HAN = re.compile(r"[\u3400-\u9fff]")
FOLIO = re.compile(r"\[[0-9]+[ab](?:\.[0-9]+)?\]")
EDITORIAL_INSERTS = (
    "十定品之一十定品",
    "第二十七之一",
    "之二十定品",
    "第二十七之二",
    "之三十定品",
    "第二十七之三",
    "之四十定品",
    "第二十七之四",
)


def compact(text):
    return re.sub(r"\s+", "", text)


def quote_stream(section):
    lines = []
    for line in section.splitlines():
        if not line.startswith(">"):
            continue
        text = line[1:]
        if text.startswith(" "):
            text = text[1:]
        if text.startswith("**EN corresponding"):
            continue
        if text.strip():
            lines.append(text)
    return compact("".join(lines))


def quote_block(text, width):
    value = compact(text)
    return "\n".join("> " + value[index:index + width] for index in range(0, len(value), width))


def replace_control_block(text, label, value, width):
    pattern = re.compile(
        rf"(<!-- L539:P27:{label} -->\n).*?(<!-- /L539:P27:{label} -->)",
        re.S,
    )
    if len(pattern.findall(text)) != 1:
        raise SystemExit(f"P27 {label} control marker count differs")
    replacement = pattern.sub(
        lambda match: match.group(1) + quote_block(value, width) + "\n" + match.group(2),
        text,
        count=1,
    )
    return replacement


def inject_opening_controls(text, paragraphs):
    alignment = json.loads(TIBETAN_ALIGNMENT.read_text(encoding="utf-8"))
    chapter = next(item for item in alignment["chapters"] if item["pin"] == "品27")
    control = chapter["control"]
    source = ROOT / control["source_path"]
    if hashlib.sha256(source.read_bytes()).hexdigest() != control["source_sha256"]:
        raise SystemExit("P27 Tibetan source SHA-256 differs")
    raw = source.read_text(encoding="utf-8")
    start = raw.index(control["marker"]) + len(control["marker"])
    end = raw.index(control["end_marker"], start)
    normalized = compact(FOLIO.sub("", raw[start:end]))
    expected = normalized[:control["window_chars"]]
    if len(expected) != 400:
        raise SystemExit("P27 Tibetan opening length differs")
    if hashlib.sha256(expected.encode("utf-8")).hexdigest() != control["window_sha256"]:
        raise SystemExit("P27 Tibetan opening SHA-256 differs")
    if chapter["bo_open"] != expected:
        raise SystemExit("P27 Tibetan alignment opening differs")
    updated = replace_control_block(text, "TIBETAN-OPEN", expected, 120)
    updated = replace_control_block(updated, "HAN-OPEN", paragraphs[0], 88)
    return updated, expected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    text = DOC.read_text(encoding="utf-8")
    start = text.index(START)
    end = text.index(END, start)
    section = text[start:end]
    paragraphs = [
        paragraph
        for segment in json.loads(DATA.read_text(encoding="utf-8"))["segs"]
        for paragraph in segment["paras"]
    ]
    canonical = compact("".join(paragraphs))
    control = json.loads(CONTROL.read_text(encoding="utf-8"))["chapters"]["27"]
    if len(paragraphs) != control["paragraphs"]:
        raise SystemExit("P27 canonical paragraph count differs")
    if len(HAN.findall("".join(paragraphs))) != control["cjk"]:
        raise SystemExit("P27 canonical CJK count differs")
    if hashlib.sha256(canonical.encode("utf-8")).hexdigest() != control["compact_sha256"]:
        raise SystemExit("P27 canonical compact SHA-256 differs")
    if len(canonical) != 31139:
        raise SystemExit("P27 canonical compact length differs")

    insert_counts = {insert: section.count(insert) for insert in EDITORIAL_INSERTS}
    present = [insert for insert, count in insert_counts.items() if count]
    if present:
        if any(count != 1 for count in insert_counts.values()):
            raise SystemExit("P27 editorial insert count differs")
    cleaned = section
    for insert in present:
        cleaned = cleaned.replace(insert, "", 1)
    if "> 「\n" in cleaned:
        if cleaned.count("> 「\n") != 3:
            raise SystemExit("P27 displaced opening-quote count differs")
        cleaned = cleaned.replace("> 「\n", "")
        for number in (3, 8, 10):
            pattern = rf"(\*\*（{number}）[^\n]+\n\n)> (佛子！)"
            cleaned, count = re.subn(pattern, r"\1> 「\2", cleaned)
            if count != 1:
                raise SystemExit(f"P27 quote reattachment differs for section {number}")
    observed = quote_stream(cleaned)
    if observed != canonical:
        raise SystemExit("P27 cleaned quote stream differs from canonical")
    updated = text[:start] + cleaned + text[end:]
    updated, tibetan_opening = inject_opening_controls(updated, paragraphs)
    if args.write:
        if updated != text:
            DOC.write_text(updated, encoding="utf-8")
            print("Updated P27 canonical stream and controlled opening windows")
        else:
            print("P27 canonical stream and controlled opening windows already current")
    elif updated != text:
        raise SystemExit("P27 canonical stream or controlled opening windows need regeneration")
    print(
        f"P27 canonical quote stream OK: {len(paragraphs)} paragraphs, "
        f"{control['cjk']} CJK, {len(observed)} compact chars; "
        f"Tibetan opening {len(tibetan_opening)} chars, "
        f"SHA-256 {hashlib.sha256(tibetan_opening.encode('utf-8')).hexdigest()}"
    )


if __name__ == "__main__":
    main()
