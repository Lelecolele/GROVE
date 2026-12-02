"""GROVE W1.1: build a 'known natural protein' DB (FASTA) from all PDFBench
reference sequences, for nearest-neighbor (memorization) leakage analysis.
Also prints the record key schema so we can tell whether a temporal split is
feasible (needs accession/date fields). Stdlib only; runs on the dev box.
"""
from __future__ import annotations
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDFBENCH = ROOT / "data" / "cache" / "pdfbench-src"
OUT = ROOT / "data" / "processed" / "grove_w1_refs.fasta"
FILES = [
    PDFBENCH / "example/data/decription-guided/ProDVa.json",
    PDFBENCH / "example/data/keyword-guided/ipr-go/CFP-Gen.json",
]
AA = set("ACDEFGHIKLMNPQRSTVWY")


def clean(s: str) -> str:
    return re.sub(r"[^A-Za-z]", "", s or "").upper()


def main():
    seen = {}
    for path in FILES:
        records = json.loads(Path(path).read_text(encoding="utf-8"))
        print(f"{path.name}: {len(records)} records; first-record keys = {sorted(records[0].keys())[:20]}")
        for rec in records:
            ref = clean(rec.get("reference", ""))
            if len(ref) >= 20 and set(ref) <= AA:
                seen.setdefault(ref, f"ref_{len(seen)}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for seq, rid in seen.items():
            f.write(f">{rid}\n{seq}\n")
    print(f"wrote {len(seen)} unique reference proteins to {OUT}")


if __name__ == "__main__":
    main()
