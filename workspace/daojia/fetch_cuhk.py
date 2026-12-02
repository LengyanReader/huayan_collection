# -*- coding: utf-8 -*-
"""Snapshot CUHK ancient-character forms and modern glosses separately."""
import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "sources"
MANIFEST = ROOT / "manifest.json"
BASE = "https://humanum.arts.cuhk.edu.hk/Lexis/lexi-mf/search.php"
UA = "huayan_collection-daojia-research/0.1 (low-rate manual research)"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()



def extract_forms(soup, word):
    lines = [f"香港中文大學《漢語多功能字庫》「{word}」條字形字例", f"來源：{BASE}?word={requests.utils.quote(word)}"]
    for label in ("金文", "甲骨", "簡帛文字"):
        th = next((x for x in soup.find_all("th") if x.get_text(strip=True) == label), None)
        if th is None:
            lines.append(f"{label}：頁面未設此欄")
            continue
        table = th.find_parent("table")
        imgs = table.find_all("img") if table else []
        count_text = ""
        if table:
            match = re.search(r"字例:\s*([0-9]+/[0-9]+)", table.get_text(" ", strip=True))
            count_text = match.group(1) if match else ""
        lines.append(f"{label}：字例 {count_text or '未標示'}；本快照列圖 {len(imgs)}")
        for idx, img in enumerate(imgs, 1):
            hover = html.unescape(img.get("onmouseover", ""))
            match = re.search(r"mouseoverlayer\(1,\s*'(.*)'\)", hover, re.S)
            label_text = match.group(1) if match else img.get("src", "")
            label_text = re.sub(r"<[^>]+>", " ", label_text)
            label_text = re.sub(r"\s+", " ", label_text).strip()
            lines.append(f"  {idx}. {label_text}")
    return "\n".join(lines) + "\n"


def extract_gloss(soup):
    b = next((x for x in soup.find_all("b") if x.get_text(strip=True) == "形義通解"), None)
    if b is None:
        raise RuntimeError("形義通解 section not found")
    tr = b.find_parent("tr")
    content_tr = tr.find_next_sibling("tr")
    if content_tr is None:
        raise RuntimeError("形義通解 content row not found")
    for br in content_tr.find_all("br"):
        br.replace_with("\n")
    for div in content_tr.find_all("div", style=lambda value: value and "float:right" in value):
        div.decompose()
    text = content_tr.get_text("\n", strip=False)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return "香港中文大學《漢語多功能字庫》形義通解（現代解釋）\n" + text.strip() + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    for word, key in (("道", "dao"), ("家", "jia")):
        response = requests.get(BASE, params={"word": word}, headers={"User-Agent": UA}, timeout=90)
        response.raise_for_status()
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")
        raw_path = OUT / f"cuhk_{key}.raw.html"
        forms_path = OUT / f"cuhk_{key}_forms.txt"
        gloss_path = OUT / f"cuhk_{key}_gloss.txt"
        raw_path.write_text(response.text, encoding="utf-8")
        forms_path.write_text(extract_forms(soup, word), encoding="utf-8")
        gloss_path.write_text(extract_gloss(soup), encoding="utf-8")
        url = f"{BASE}?word={requests.utils.quote(word)}"
        common = {
            "title": f"漢語多功能字庫「{word}」",
            "url": url,
            "fetched_at": now,
            "raw_local_path": str(raw_path.relative_to(ROOT)).replace("\\", "/"),
            "raw_sha256": sha256(raw_path),
            "source_type": "cuhk_ancient_character_database",
            "edition_note": "香港中文大學權威字庫數字頁；字形字例與現代形義通解分層保存，不視為出土原件。",
        }
        manifest[f"cuhk_{key}_forms"] = {
            **common,
            "local_path": str(forms_path.relative_to(ROOT)).replace("\\", "/"),
            "evidence_tier": "A",
            "usable_for_quotes": True,
            "chars": len(forms_path.read_text(encoding="utf-8")),
            "sha256": {"txt": sha256(forms_path)},
        }
        manifest[f"cuhk_{key}_gloss"] = {
            **common,
            "local_path": str(gloss_path.relative_to(ROOT)).replace("\\", "/"),
            "evidence_tier": "D",
            "usable_for_quotes": True,
            "chars": len(gloss_path.read_text(encoding="utf-8")),
            "sha256": {"txt": sha256(gloss_path)},
        }
        print(f"OK {word}: forms={manifest[f'cuhk_{key}_forms']['chars']} chars; gloss={manifest[f'cuhk_{key}_gloss']['chars']} chars")
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("manifest keys:", len(manifest))


if __name__ == "__main__":
    main()
