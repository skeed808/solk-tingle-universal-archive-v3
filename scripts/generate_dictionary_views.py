#!/usr/bin/env python3
"""Generate CSV and Markdown views from canonical Solk Tingle JSON dictionaries."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "02_DICTIONARY"
def load(name, key):
    return json.loads((D / name).read_text(encoding="utf-8"))[key]
def write_csv(name, rows, fields):
    with (D / name).open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
entries = load("A-Z-LEXICON.json", "entries")
write_csv("A-Z-LEXICON.csv", entries, ["term", "gloss", "status", "category", "provenance", "approval"])
compounds = load("COMPOUNDS.json", "compounds")
write_csv("COMPOUNDS.csv", compounds, ["form", "meaning", "status", "provenance", "approval"])
lines = ["# Master Dictionary — Solk Tingle", "", "> Generated from `A-Z-LEXICON.json`. Edit the JSON source, then regenerate this file.", ""]
for e in entries:
    term = e.get("term", "") + (" *" if e.get("status") in ("provisional", "pending") else "")
    lines += [f"## {term}", "", e.get("gloss", ""), "", f"- Status: `{e.get('status', 'unspecified')}`", f"- Category: `{e.get('category', 'unspecified')}`", f"- Provenance: `{e.get('provenance', 'not recorded')}`", ""]
(D / "MASTER-DICTIONARY.md").write_text("\n".join(lines), encoding="utf-8")
print("Generated dictionary CSV and Markdown views.")
