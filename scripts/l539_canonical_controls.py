import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]
XML_PATH = ROOT / "data/references/cbeta/T10n0279.xml"
DATA_DIR = ROOT / "web/demo/data/sutra/c80"
CONTROL_PATH = ROOT / "data/research/l539_canonical_controls.json"
ALIGNMENT_B3 = ROOT / "data/alignment/tibetan_zhuhuju_b3.json"
ALIGNMENT_B5 = ROOT / "data/alignment/tibetan_zhuhuju_b5.json"
TIBETAN_DIR = ROOT / "data/references/tibetan/derge_kangyur/avatamsaka"
SKIP = {"note", "rdg", "mulu", "pb", "anchor", "app"}
HAN = re.compile(r"[\u3400-\u9fff]")
FOLIO = re.compile(r"\[[0-9]+[ab](?:\.[0-9]+)?\]")
EXPECTED = {
    22: {"paragraphs": 13, "cjk": 5333, "joined_chars": 6764,
         "joined_sha256": "714b135b87a1ce1166798584cb3c0cfb7e4938cdb87d2c53a11e5d3826067c70"},
    27: {"paragraphs": 57, "cjk": 26981, "joined_chars": 32781,
         "joined_sha256": "357e7d5d246bdd3fb6473ded1c5d2eb209f38a485853287864c0c022ea9b0b9c"},
}
TIBETAN_EXPECTED = {
    22: {
        "chapter": 27, "marker": "{T44-27}", "end_marker": "{T44-28}",
        "source_sha256": "9a09ab79318319ff50d2a206270152d0dbbfbe6b03588134a8496eb030322528",
        "start": 1018410, "end": 1058443, "raw_chars": 40033,
        "clean_chars": 38281, "norm_chars": 37006,
        "norm_sha256": "bb0019e953764b28c6cf1283aec59d8013502d8db395a5419ae8fb73a231d85d",
        "bo_open_sha256": "a15d083202eaa3b91a20ae4d38bd04d60ee33537c775f8ff7fe6435f2216f047",
        "folio_before_marker": "333b.2",
        "name_list_chars": 471,
        "name_list_sha256": "2b69f52c7128ec0386dbe260a49f815b4c71454627548892b39d8164b97bbe63",
        "term_counts": {},
        "legacy_window_sha256": "18a471af2a89b50bde8412c409a44166d15abd0cc0c350709cd0a40199daf71d",
    },
    27: {
        "chapter": 33, "marker": "{T44-33}", "end_marker": "{T44-34}",
        "source_sha256": "a560e81f75ded567ca422a532718d8fc846ad36086ae317d4ad0b5df07150ed4",
        "start": 834889, "end": 1018412, "raw_chars": 183523,
        "clean_chars": 175247, "norm_chars": 171057,
        "norm_sha256": "5a0e374baaebd26ddf51d3313135d42a24a76afb3d85f407f3b114d1bdf32854",
        "bo_open_sha256": "e4c199d52bf752b41d8b3cfca917368b0c9d40b61431e51e381771c78dd272dd",
        "folio_before_marker": "289b.7",
        "term_counts": {"ཏིང་ངེ་འཛིན": 128, "ཀུན་ཏུ་བཟང་པོ": 96},
        "legacy_window_sha256": "caea3da141716f6a5ec6f91a13de1aea6582a86599ed551a786049b90ee9419a",
    },
}


def local(tag):
    return tag.rsplit("}", 1)[-1]


def inner_text(element):
    parts = [element.text or ""]
    for child in element:
        if local(child.tag) not in SKIP:
            parts.append(inner_text(child))
        parts.append(child.tail or "")
    return "".join(parts)


def visible_descendants(element):
    for child in element:
        if local(child.tag) in SKIP:
            continue
        yield child
        yield from visible_descendants(child)


def cjk_count(text):
    return len(HAN.findall(text))


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def locate_pin(root, pin):
    return next(
        div for div in root.iter()
        if local(div.tag) == "div"
        and div.attrib.get("type") == "pin"
        and any(
            local(child.tag) == "mulu"
            and child.attrib.get("n") == str(pin)
            and child.attrib.get("type") == "品"
            for child in div
        )
    )


def extract_chapter(raw, root, pin):
    div = locate_pin(root, pin)
    mulu_pos = raw.find(f'n="{pin}" type="品"')
    pin_pos = raw.rfind('<cb:div type="pin">', 0, mulu_pos)
    prefix = raw[:pin_pos]
    volume_marks = re.findall(r'<milestone n="(\d+)" unit="juan"/>', prefix)
    volume = int(volume_marks[-1])
    paragraphs = []
    for element in visible_descendants(div):
        if local(element.tag) == "milestone" and element.attrib.get("unit") == "juan":
            volume = int(element.attrib["n"])
        elif local(element.tag) == "p":
            text = inner_text(element).strip()
            if text:
                paragraphs.append({"v": volume, "text": text})

    segs = []
    for paragraph in paragraphs:
        if not segs or segs[-1]["v"] != paragraph["v"]:
            segs.append({"v": paragraph["v"], "paras": []})
        segs[-1]["paras"].append(paragraph["text"])

    mulu = next(
        child for child in div
        if local(child.tag) == "mulu" and child.attrib.get("n") == str(pin)
    )
    title = re.sub(r"^\d+\s*", "", inner_text(mulu).strip())
    joined = "".join(paragraph["text"] for paragraph in paragraphs)
    compact = re.sub(r"\s+", "", joined)
    line = raw.count("\n", 0, raw.find(f'n="{pin}" type="品"')) + 1
    chapter = {
        "p": pin,
        "title": title,
        "segs": segs,
    }
    control = {
        "xml_mulu_line": line,
        "volumes": [segment["v"] for segment in segs],
        "paragraphs": len(paragraphs),
        "lg": sum(1 for element in visible_descendants(div) if local(element.tag) == "lg"),
        "cjk": cjk_count(joined),
        "paragraph_cjk": [cjk_count(paragraph["text"]) for paragraph in paragraphs],
        "joined_chars": len(joined),
        "joined_sha256": sha256_text(joined),
        "compact_chars": len(compact),
        "compact_sha256": sha256_text(compact),
        "sutra_data": f"web/demo/data/sutra/c80/p{pin:03d}.json",
    }
    return chapter, control


def find_record(document, pin):
    if isinstance(document, dict):
        if document.get("pin") == pin:
            return document
        for value in document.values():
            found = find_record(value, pin)
            if found is not None:
                return found
    elif isinstance(document, list):
        for value in document:
            found = find_record(value, pin)
            if found is not None:
                return found
    return None


def extract_tibetan(pin):
    expected = TIBETAN_EXPECTED[pin]
    matches = []
    for path in TIBETAN_DIR.glob("*.txt"):
        raw = path.read_text(encoding="utf-8")
        if expected["marker"] in raw and expected["end_marker"] in raw:
            matches.append((path, raw))
    if len(matches) != 1:
        raise SystemExit(f"P{pin}: expected one Tibetan source, found {len(matches)}")
    path, raw = matches[0]
    source_sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
    if source_sha256 != expected["source_sha256"]:
        raise SystemExit(f"P{pin}: Tibetan source SHA-256 differs")
    marker_pos = raw.index(expected["marker"])
    start = marker_pos + len(expected["marker"])
    end = raw.index(expected["end_marker"], start)
    folios = list(FOLIO.finditer(raw[:marker_pos]))
    folio = folios[-1].group(0)[1:-1]
    chapter_raw = raw[start:end]
    clean = FOLIO.sub("", chapter_raw)
    body = re.sub(r"\s+", "", clean)
    bo_open = body[:400]
    name_list = None
    name_list_chars = None
    if pin == 22:
        name_list_end = "བླའི་གཏེར་ཏེ།"
        name_list_chars = body.index(name_list_end) + len(name_list_end)
        name_list = body[:name_list_chars]
    control = {
        "chapter": expected["chapter"],
        "source_path": path.relative_to(ROOT).as_posix(),
        "source_sha256": source_sha256,
        "marker": expected["marker"],
        "end_marker": expected["end_marker"],
        "offset_units": "python_unicode_characters",
        "start": start,
        "end": end,
        "folio_before_marker": folio,
        "raw_chars": len(chapter_raw),
        "clean_chars": len(clean),
        "norm_chars": len(body),
        "norm_sha256": sha256_text(body),
        "window_chars": len(bo_open),
        "window_sha256": sha256_text(bo_open),
        "normalization": "remove bracketed folio markers, then remove all whitespace",
        "term_counts": {term: body.count(term) for term in expected["term_counts"]},
        "legacy_window_sha256": expected["legacy_window_sha256"],
    }
    if name_list is not None:
        control["name_list_chars"] = name_list_chars
        control["name_list_sha256"] = sha256_text(name_list)
    for key in ("chapter", "start", "end", "folio_before_marker", "raw_chars",
                "clean_chars", "norm_chars", "norm_sha256", "bo_open_sha256",
                "name_list_chars", "name_list_sha256"):
        observed = control["window_sha256"] if key == "bo_open_sha256" else control.get(key)
        if observed != expected.get(key):
            raise SystemExit(f"P{pin} Tibetan {key}: expected {expected.get(key)}, observed {observed}")
    if control["term_counts"] != expected["term_counts"]:
        raise SystemExit(f"P{pin}: Tibetan term counts differ")
    return control, bo_open


def update_alignments(tibetan_controls, windows):
    b3 = json.loads(ALIGNMENT_B3.read_text(encoding="utf-8"))
    b5 = json.loads(ALIGNMENT_B5.read_text(encoding="utf-8"))
    p22 = find_record(b3, "品22")
    p27 = find_record(b5, "品27")
    if p22 is None or p27 is None:
        raise SystemExit("P22/P27 alignment records not found")

    legacy22 = p22["bo_open"]
    legacy27 = p27["bo_open"]
    if sha256_text(legacy22) not in {
        TIBETAN_EXPECTED[22]["legacy_window_sha256"],
        TIBETAN_EXPECTED[22]["bo_open_sha256"],
    }:
        raise SystemExit("P22 alignment window differs")
    if sha256_text(legacy27) not in {
        TIBETAN_EXPECTED[27]["legacy_window_sha256"],
        TIBETAN_EXPECTED[27]["bo_open_sha256"],
    }:
        raise SystemExit("P27 alignment window differs")

    p22.update({
        "off": tibetan_controls["22"]["start"],
        "bo_open": windows[22],
        "control": tibetan_controls["22"],
        "legacy": {
            "off": 954313,
            "bo_open_sha256": TIBETAN_EXPECTED[22]["legacy_window_sha256"],
            "issue": "旧偏移位于藏章26；bo_open 混入章26末段与章界，不能作为藏章27开篇。",
        },
    })
    p27.update({
        "bo_open": windows[27],
        "control": tibetan_controls["27"],
        "legacy": {
            "bo_open_sha256": TIBETAN_EXPECTED[27]["legacy_window_sha256"],
            "term_counts": {"ཏིང་ངེ་འཛིན": 128, "ཀུན་ཏུ་བཟང་པོ": 97},
            "issue": "旧 bo_open 混入藏章32末句与章标记；普贤97在完整章33窗口中不可复现。",
        },
    })
    p27["rows"][2][3] = "藏 ཏིང་ངེ་འཛིན ×128（完整章33：norm 171,057字符，含章末结式）"
    p27["shidu"] = p27["shidu"].replace(
        "（藏 ཀུན་ཏུ་བཟང་པོ 97 见于本章）",
        "（藏 ཀུན་ཏུ་བཟང་པོ 96 见于完整 marker 章窗：norm 171,057字符，含章末结式；旧97不可复现）",
    )
    return b3, b5


def write_json(path, document, compact=False):
    if compact:
        text = json.dumps(document, ensure_ascii=False, separators=(",", ":"))
    else:
        text = json.dumps(document, ensure_ascii=False, indent=1) + "\n"
    path.write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    source_bytes = XML_PATH.read_bytes()
    raw = source_bytes.decode("utf-8")
    root = ET.fromstring(source_bytes)
    chapters = {}
    controls = {}
    for pin in (22, 27):
        chapter, control = extract_chapter(raw, root, pin)
        for key, expected in EXPECTED[pin].items():
            observed = control[key]
            if observed != expected:
                raise SystemExit(f"P{pin} {key}: expected {expected}, observed {observed}")
        chapters[pin] = chapter
        controls[str(pin)] = control

    tibetan_controls = {}
    tibetan_windows = {}
    for pin in (22, 27):
        tibetan_controls[str(pin)], tibetan_windows[pin] = extract_tibetan(pin)

    alignments = update_alignments(tibetan_controls, tibetan_windows)
    document = {
        "date": "2026-11-28",
        "source": {
            "path": "data/references/cbeta/T10n0279.xml",
            "bytes": len(source_bytes),
            "sha256": hashlib.sha256(source_bytes).hexdigest(),
        },
        "extraction": {
            "pin": 'div type="pin" with mulu type="品"',
            "skip_nodes": sorted(SKIP),
            "preserve_skipped_node_tails": True,
            "paragraph_text": "inner text stripped at paragraph boundaries; internal whitespace retained",
            "compact": "all whitespace removed from the joined paragraph sequence",
        },
        "chapters": controls,
        "tibetan_chapters": tibetan_controls,
    }

    if args.write:
        for pin, chapter in chapters.items():
            write_json(DATA_DIR / f"p{pin:03d}.json", chapter, compact=True)
        write_json(CONTROL_PATH, document)
        write_json(ALIGNMENT_B3, alignments[0])
        write_json(ALIGNMENT_B5, alignments[1])
        print("Wrote P22/P27 canonical sutra JSON, Tibetan alignments and control metadata")
    else:
        stored_control = json.loads(CONTROL_PATH.read_text(encoding="utf-8"))
        if stored_control != document:
            raise SystemExit("Canonical control metadata differs from the source-derived control")
        for pin, chapter in chapters.items():
            stored = json.loads((DATA_DIR / f"p{pin:03d}.json").read_text(encoding="utf-8"))
            if stored != chapter:
                raise SystemExit(f"P{pin} sutra JSON differs from the XML-derived chapter")
        for path, expected in zip((ALIGNMENT_B3, ALIGNMENT_B5), alignments):
            if json.loads(path.read_text(encoding="utf-8")) != expected:
                raise SystemExit(f"{path.name} differs from the source-derived alignment")

    for pin, control in controls.items():
        print(
            f"P{pin}: {control['paragraphs']}p/{control['lg']}lg, "
            f"{control['cjk']} CJK, vols {control['volumes']}, "
            f"sha256 {control['joined_sha256']}"
        )
    for pin, control in tibetan_controls.items():
        print(
            f"P{pin}/T44-{control['chapter']}: {control['norm_chars']} norm chars, "
            f"start {control['start']}, folio {control['folio_before_marker']}, "
            f"terms {control['term_counts']}"
        )
    print("Canonical controls OK")


if __name__ == "__main__":
    main()
