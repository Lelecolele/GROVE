"""GROVE W3: build a multi-response candidate set for verifier-guided reranking.

For each CFP-Gen keyword spec we keep ALL valid responses (#1..#k) so a reranker
has something to choose from. Output columns are compatible with the parameterized
ProTrek/NN scorers (cand_id, seq, function_text, negative_text) plus spec_id and
resp_idx for the rerank analysis. Only specs with >=2 valid responses are kept.
Stdlib only; dev box.
"""
from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "cache" / "pdfbench-src" / "example/data/keyword-guided/ipr-go/CFP-Gen.json"
OUT = ROOT / "data" / "processed" / "grove_w3_candidates.csv"
AA = set("ACDEFGHIKLMNPQRSTVWY")
MIN_LEN, MAX_LEN = 40, 400


def clean(s):
    return re.sub(r"[^A-Za-z]", "", s or "").upper()


def terms(rec):
    ipr = [i.get("InterPro-Name", "") for i in rec.get("InterPro", []) if isinstance(i, dict)]
    go = [i.get("GO-Name", "") for i in rec.get("Gene Ontology (molecular function)", []) if isinstance(i, dict)]
    return "; ".join(t.strip() for t in ipr + go if t and t.strip())


def ok(seq):
    return MIN_LEN <= len(seq) <= MAX_LEN and set(seq) <= AA


def main():
    records = json.loads(SRC.read_text(encoding="utf-8"))
    fpool = [terms(r) for r in records]
    rows = []
    for idx, rec in enumerate(records):
        ft = terms(rec)
        if not ft:
            continue
        neg = fpool[(idx + 7) % len(fpool)]
        rkeys = sorted(k for k in rec if re.fullmatch(r"response#\d+", k))
        valid = [(int(k.split("#")[1]), clean(rec[k])) for k in rkeys]
        valid = [(ri, s) for ri, s in valid if ok(s)]
        if len(valid) < 2:
            continue
        for ri, seq in valid:
            rows.append({"cand_id": f"cfg{idx}_r{ri}", "spec_id": idx, "resp_idx": ri,
                         "seq": seq, "function_text": ft, "negative_text": neg})
    fields = ["cand_id", "spec_id", "resp_idx", "seq", "function_text", "negative_text"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    n_specs = len({r["spec_id"] for r in rows})
    print(f"wrote {OUT} rows={len(rows)} specs={n_specs} (avg {len(rows)/max(n_specs,1):.2f} resp/spec)")


if __name__ == "__main__":
    raise SystemExit(main())
