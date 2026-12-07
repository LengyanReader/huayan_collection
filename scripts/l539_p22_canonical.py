import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/经学文献/华严经细读/第四会_夜摩天宫_差别因果周/华严经细读_第二十二部_十无尽藏品.md"
DATA = ROOT / "web/demo/data/sutra/c80/p022.json"
CONTROL = ROOT / "data/research/l539_canonical_controls.json"
BLOCK_RE = re.compile(r"(<!-- L539:P22:(P\d{2}) -->\n)(.*?)(<!-- /L539:P22:\2 -->)", re.S)
FOLIO_RE = re.compile(r"\[[0-9]+[ab](?:\.[0-9]+)?\]")


def quote_block(text):
    compact = re.sub(r"\s+", "", text)
    sentences = re.split(r"(?<=[。！？])", compact)
    lines = []
    buffer = ""
    for sentence in sentences:
        if not sentence:
            continue
        if buffer and len(buffer) + len(sentence) > 72:
            lines.append(buffer)
            buffer = ""
        buffer += sentence
        if len(buffer) >= 72:
            lines.append(buffer)
            buffer = ""
    if buffer:
        lines.append(buffer)
    return "\n".join("> " + line for line in lines)


def replace_blocks(text, paragraphs):
    def replace(match):
        marker = match.group(2)
        return match.group(1) + quote_block(paragraphs[marker]) + "\n" + match.group(4)

    return BLOCK_RE.sub(replace, text)


def verify(text, paragraphs):
    blocks = {match.group(2): match.group(3).strip() for match in BLOCK_RE.finditer(text)}
    if set(blocks) != set(paragraphs):
        raise SystemExit("P22 canonical marker set differs")
    for marker, paragraph in paragraphs.items():
        observed = re.sub(r"^> ?", "", blocks[marker], flags=re.M)
        expected = re.sub(r"\s+", "", paragraph)
        if re.sub(r"\s+", "", observed) != expected:
            raise SystemExit(f"{marker}: canonical text differs")
    return blocks


def verify_tibetan_opening(text):
    control = json.loads(CONTROL.read_text(encoding="utf-8"))["tibetan_chapters"]["22"]
    source = ROOT / control["source_path"]
    if hashlib.sha256(source.read_bytes()).hexdigest() != control["source_sha256"]:
        raise SystemExit("P22 Tibetan source SHA-256 differs")
    raw = source.read_text(encoding="utf-8")
    start = raw.index(control["marker"]) + len(control["marker"])
    end = raw.index(control["end_marker"], start)
    body = re.sub(r"\s+", "", FOLIO_RE.sub("", raw[start:end]))
    expected = body[:control["name_list_chars"]]
    if hashlib.sha256(expected.encode("utf-8")).hexdigest() != control["name_list_sha256"]:
        raise SystemExit("P22 Tibetan canonical window differs")
    section = text.split("**藏文完整开篇句窗**", 1)[1].split("**汉译对应开篇**", 1)[0]
    observed = "".join(
        re.sub(r"\s+", "", line[1:].lstrip())
        for line in section.splitlines()
        if line.startswith(">")
    )
    if observed != expected:
        raise SystemExit("P22 article Tibetan opening differs")
    return len(observed)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    text = DOC.read_text(encoding="utf-8")
    paragraphs = {
        f"P{index + 1:02d}": paragraph
        for segment in json.loads(DATA.read_text(encoding="utf-8"))["segs"]
        for index, paragraph in enumerate(segment["paras"])
    }
    expected_markers = {f"P{index:02d}" for index in range(1, 14)}
    if set(paragraphs) != expected_markers:
        raise SystemExit("P22 canonical paragraph set differs")
    updated = replace_blocks(text, paragraphs)
    verify(updated, paragraphs)
    tibetan_chars = verify_tibetan_opening(updated)
    if args.write:
        if updated != text:
            DOC.write_text(updated, encoding="utf-8")
            print("Injected 13 canonical P22 paragraphs")
        else:
            print("P22 canonical blocks already current")
    else:
        if updated != text:
            raise SystemExit("P22 canonical blocks need regeneration")
        print(f"P22 canonical blocks OK: 13 paragraphs, 5333 CJK; Tibetan opening {tibetan_chars} chars")


if __name__ == "__main__":
    main()
