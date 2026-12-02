"""GROVE W3: build ProDVa multi-response set for verifier reranking.

ProDVa has 3 responses per spec. We build a candidate set with all 3 responses
per spec (like CFP-Gen W3), then score with ProTrek + NN and test whether
verifier-guided reranking also works on description-guided tasks.

Sample 300 specs × 3 responses = 900 candidates (tractable for ProTrek scoring).
"""
from __future__ import annotations
import csv, json, re, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "cache" / "pdfbench-src" / "example" / "data" / "decription-guided" / "ProDVa.json"
OUT = ROOT / "data" / "processed" / "grove_w3_prodva_candidates.csv"
AA = set("ACDEFGHIKLMNPQRSTVWY")
MIN_LEN, MAX_LEN = 40, 600
SEED = 20260624
SAMPLE_N = 300


def clean(s):
    return re.sub(r"[^A-Za-z]", "", s or "").upper()


def ok(seq):
    return MIN_LEN <= len(seq) <= MAX_LEN and all(c in AA for c in seq)


def main():
    rng = random.Random(SEED)
    records = json.loads(SRC.read_text(encoding="utf-8"))

    specs = []
    for idx, rec in enumerate(records):
        ft = (rec.get("instruction") or "").strip()
        if not ft or len(ft) < 20:
            continue
        resps = []
        for k in ("response#1", "response#2", "response#3"):
            s = clean(rec.get(k, ""))
            if ok(s):
                resps.append(s)
        if len(resps) == 3:
            specs.append({"spec_id": idx, "function_text": ft, "resps": resps})

    rng.shuffle(specs)
    specs = specs[:SAMPLE_N]
    fpool = [s["function_text"] for s in specs]

    rows = []
    for i, s in enumerate(specs):
        neg = fpool[(i + 7) % len(fpool)]
        for ri, seq in enumerate(s["resps"]):
            rows.append({
                "cand_id": f"prodva_{s['spec_id']}_r{ri}",
                "system": "prodva",
                "spec_id": s["spec_id"],
                "response_idx": ri,
                "seq": seq,
                "function_text": s["function_text"][:500],
                "negative_text": neg[:500],
            })

    fields = ["cand_id", "system", "spec_id", "response_idx", "seq", "function_text", "negative_text"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {OUT.name}: {len(rows)} rows, {len(specs)} specs × 3 responses")


if __name__ == "__main__":
    raise SystemExit(main())
