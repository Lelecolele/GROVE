"""GROVE W2: build a multi-system candidate set on a COMMON spec set.

PDFBench ships one generator per task, so to compare systems on identical function
specs we pair the real generator against a trivial retrieval baseline on the
CFP-Gen keyword task (260 records, each with GO/InterPro terms + a reference protein):

  system=cfpgen     -> CFP-Gen response#1 (a real function-conditioned generator)
  system=retrieval  -> the record's reference protein (a 'just return a known
                       matching protein' baseline; nearest-ref identity = 1.0)

The honest-evaluation claim: retrieval should top the STANDARD (raw ProTrek) leaderboard
yet collapse under novelty-controlled honest evaluation. Output columns are compatible
with the (parameterized) ProTrek/NN scorers. Stdlib only; dev box.
"""
from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "cache" / "pdfbench-src" / "example/data/keyword-guided/ipr-go/CFP-Gen.json"
OUT = ROOT / "data" / "processed" / "grove_w2_candidates.csv"
AA = set("ACDEFGHIKLMNPQRSTVWY")
MIN_LEN, MAX_LEN = 40, 400


def clean(s):
    return re.sub(r"[^A-Za-z]", "", s or "").upper()


def terms(rec):
    ipr = [i.get("InterPro-Name", "") for i in rec.get("InterPro", []) if isinstance(i, dict)]
    go = [i.get("GO-Name", "") for i in rec.get("Gene Ontology (molecular function)", []) if isinstance(i, dict)]
    return "; ".join(t.strip() for t in ipr + go if t and t.strip())


def first_resp(rec):
    keys = sorted(k for k in rec if re.fullmatch(r"response#\d+", k))
    return clean(rec[keys[0]]) if keys else ""


def ok(seq):
    return MIN_LEN <= len(seq) <= MAX_LEN and set(seq) <= AA


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    specs = []
    for idx, rec in enumerate(records):
        ft = terms(rec)
        ref = clean(rec.get("reference", ""))
        gen = first_resp(rec)
        if ft:
            specs.append({"spec_id": idx, "function_text": ft, "ref": ref, "gen": gen})
    fpool = [s["function_text"] for s in specs]
    rows = []
    for s in specs:
        # deterministic mismatched negative function from another spec
        neg = fpool[(s["spec_id"] + 7) % len(fpool)]
        for system, seq in (("cfpgen", s["gen"]), ("retrieval", s["ref"])):
            if ok(seq):
                rows.append({
                    "cand_id": f"{system}_{s['spec_id']}", "system": system,
                    "spec_id": s["spec_id"], "seq": seq,
                    "function_text": s["function_text"], "negative_text": neg,
                })
    fields = ["cand_id", "system", "spec_id", "seq", "function_text", "negative_text"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    c = Counter(r["system"] for r in rows)
    print(f"wrote {OUT} rows={len(rows)} specs={len(specs)} systems={dict(c)}")


if __name__ == "__main__":
    raise SystemExit(main())
