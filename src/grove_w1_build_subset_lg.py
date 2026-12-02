"""GROVE W1 large: build 500-candidate balanced evaluation subset.

Same logic as grove_w1_build_subset.py but with N_PER_CLASS_PER_TASK=125
to produce ~500 candidates. The larger sample tightens Wilson CIs for the retained axis-disagreement analysis.
"""
from __future__ import annotations
import csv, json, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PDFBENCH = ROOT / "data" / "cache" / "pdfbench-src"
OUT = ROOT / "data" / "processed" / "grove_w1_subset_lg.csv"
AA = set("ACDEFGHIKLMNPQRSTVWY")

N_PER_CLASS_PER_TASK = 125
MIN_LEN, MAX_LEN = 40, 400
SEED = 20260624

INPUTS = [
    ("description", "ProDVa", PDFBENCH / "example/data/decription-guided/ProDVa.json"),
    ("keyword", "CFP-Gen", PDFBENCH / "example/data/keyword-guided/ipr-go/CFP-Gen.json"),
]

REP5_THRESH = 0.15


def clean(s):
    return re.sub(r"[^A-Za-z]", "", s or "").upper()


def rep5(seq):
    if len(seq) < 5:
        return 1.0
    kmers = [seq[i:i+5] for i in range(len(seq)-4)]
    return 1 - len(set(kmers)) / len(kmers)


def terms_kw(rec):
    ipr = [i.get("InterPro-Name", "") for i in rec.get("InterPro", []) if isinstance(i, dict)]
    go = [i.get("GO-Name", "") for i in rec.get("Gene Ontology (molecular function)", []) if isinstance(i, dict)]
    return "; ".join(t.strip() for t in ipr + go if t and t.strip())


def terms_desc(rec):
    return (rec.get("instruction") or "").strip()


def main():
    rng = random.Random(SEED)
    pool = []
    for task, gen, path in INPUTS:
        data = json.loads(path.read_text(encoding="utf-8"))
        tfn = terms_desc if task == "description" else terms_kw
        for idx, rec in enumerate(data):
            ft = tfn(rec)
            if not ft or len(ft) < 10:
                continue
            ref = clean(rec.get("reference", ""))
            for ri in range(1, 4):
                s = clean(rec.get(f"response#{ri}", ""))
                if MIN_LEN <= len(s) <= MAX_LEN and set(s) <= AA:
                    r5 = rep5(s)
                    pool.append({
                        "cand_id": f"{gen.lower()}_{idx}_r{ri}",
                        "task": task, "generator": gen,
                        "spec_id": idx, "response_idx": ri,
                        "seq": s, "length": len(s),
                        "function_text": ft[:500],
                        "repeat5": round(r5, 4),
                        "is_repetitive": int(r5 > REP5_THRESH),
                        "ref_seq": ref,
                    })

    by_task_class = {}
    for r in pool:
        key = (r["task"], r["is_repetitive"])
        by_task_class.setdefault(key, []).append(r)

    selected = []
    for key, members in by_task_class.items():
        rng.shuffle(members)
        selected.extend(members[:N_PER_CLASS_PER_TASK])

    fpool = [r["function_text"] for r in selected]
    for i, r in enumerate(selected):
        r["negative_text"] = fpool[(i + 7) % len(fpool)]

    fields = ["cand_id", "task", "generator", "spec_id", "response_idx", "seq",
              "length", "function_text", "negative_text", "repeat5", "is_repetitive", "ref_seq"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(selected)

    n_clean = sum(1 for r in selected if r["is_repetitive"] == 0)
    n_rep = sum(1 for r in selected if r["is_repetitive"] == 1)
    print(f"wrote {OUT.name}: {len(selected)} candidates ({n_clean} clean, {n_rep} repetitive)")


if __name__ == "__main__":
    raise SystemExit(main())
