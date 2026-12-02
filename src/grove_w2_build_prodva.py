"""GROVE W2: build ProDVa candidate set (description-guided task).

ProDVa is a description-guided generator from PDFBench. Each record has a
natural-language instruction, a reference protein, and 3 responses. We pair
the generator (response#1) against a retrieval baseline (reference protein)
to test the ranking-flip on description-guided tasks, complementing the
CFP-Gen keyword-guided experiment.

We sample a subset to keep scoring tractable (ProTrek on 5876*2 would take
hours). Sample 500 specs (1000 candidates total).
"""
from __future__ import annotations
import csv, json, re, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "cache" / "pdfbench-src" / "example" / "data" / "decription-guided" / "ProDVa.json"
OUT = ROOT / "data" / "processed" / "grove_w2_prodva_candidates.csv"
AA = set("ACDEFGHIKLMNPQRSTVWY")
MIN_LEN, MAX_LEN = 40, 600
SEED = 20260624
SAMPLE_N = 500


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
        ref = clean(rec.get("reference", ""))
        gen = clean(rec.get("response#1", ""))
        if ft and len(ft) > 20:
            specs.append({"spec_id": idx, "function_text": ft, "ref": ref, "gen": gen})

    rng.shuffle(specs)
    specs = specs[:SAMPLE_N]

    fpool = [s["function_text"] for s in specs]
    rows = []
    for s in specs:
        neg = fpool[(specs.index(s) + 7) % len(fpool)]
        for system, seq in (("prodva", s["gen"]), ("retrieval_dg", s["ref"])):
            if ok(seq):
                rows.append({
                    "cand_id": f"{system}_{s['spec_id']}",
                    "system": system,
                    "spec_id": s["spec_id"],
                    "seq": seq,
                    "function_text": s["function_text"][:500],
                    "negative_text": neg[:500],
                })

    fields = ["cand_id", "system", "spec_id", "seq", "function_text", "negative_text"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    c = Counter(r["system"] for r in rows)
    shared = set(r["spec_id"] for r in rows if r["system"] == "prodva") & \
             set(r["spec_id"] for r in rows if r["system"] == "retrieval_dg")
    print(f"wrote {OUT.name}: {len(rows)} rows, systems={dict(c)}, shared_specs={len(shared)}")


if __name__ == "__main__":
    raise SystemExit(main())
