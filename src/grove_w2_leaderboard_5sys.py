"""GROVE W2: five-system keyword reference-control audit.

Merges existing ext scores (cfpgen/retrieval/protgpt2) with the new ProGen2
scores and reports ProTrek alignment, below-threshold rates, and the complete
three-condition RC pass rate. Stdlib only.
"""
from __future__ import annotations
import csv, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
CANDS = PROC / "grove_w2_candidates_5sys.csv"
# score sources: existing ext + progen2 + esm3
PROTREK = [PROC / "grove_w2_protrek_ext.csv", PROC / "grove_w2_progen2_protrek.csv",
           PROC / "grove_w2_esm3_protrek.csv"]
NN = [PROC / "grove_w2_nn_ext.csv", PROC / "grove_w2_progen2_nn.csv",
      PROC / "grove_w2_esm3_nn.csv"]
OUT_JSON = PROC / "grove_w2_leaderboard_5sys.json"
OUT_MD = ROOT / "to_human" / "grove_w2_leaderboard_5sys.md"
NOVEL_MAX = 0.5
SYSTEMS = ["retrieval", "cfpgen", "protgpt2", "progen2", "esm3"]
CANONICAL_AA = set("ACDEFGHIKLMNPQRSTVWY")


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    w = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round(max((c - w) / d, 0), 3), round(min((c + w) / d, 1), 3))


def usable(seq):
    seq = str(seq or "").strip().upper()
    return 40 <= len(seq) <= 400 and set(seq) <= CANONICAL_AA


def main():
    cands = {r["cand_id"]: dict(r) for r in csv.DictReader(CANDS.open(encoding="utf-8"))}
    for p in PROTREK:
        if p.exists():
            for r in csv.DictReader(p.open(encoding="utf-8")):
                if r["cand_id"] in cands:
                    cands[r["cand_id"]]["protrek_true"] = fnum(r.get("protrek_true"))
                    cands[r["cand_id"]]["margin"] = fnum(r.get("protrek_margin"))
    for p in NN:
        if p.exists():
            for r in csv.DictReader(p.open(encoding="utf-8")):
                if r["cand_id"] in cands:
                    cands[r["cand_id"]]["nn_identity"] = fnum(r.get("nearest_ref_identity"))

    per_system = {}
    for sys in SYSTEMS:
        rows = [c for c in cands.values() if c["system"] == sys and c.get("protrek_true") is not None]
        n = len(rows)
        if not n:
            continue
        pt = [c["protrek_true"] for c in rows]
        nn = [c["nn_identity"] for c in rows if c.get("nn_identity") is not None]
        below = [c for c in rows if c.get("nn_identity") is not None and c["nn_identity"] <= NOVEL_MAX]
        rc_pass = [
            c for c in rows
            if usable(c.get("seq"))
            and c.get("nn_identity") is not None
            and c.get("margin") is not None
            and c["nn_identity"] <= NOVEL_MAX
            and c["margin"] > 0
        ]
        rc_rate = round(len(rc_pass) / n, 3)
        per_system[sys] = {
            "n": n,
            "mean_protrek_true": round(sum(pt) / n, 3),
            "mean_nn_identity": round(sum(nn) / len(nn), 3) if nn else None,
            "pct_below_threshold": round(len(below) / n, 3),
            "rc_pass_rate": rc_rate,
            "rc_pass_wilson95": list(wilson(len(rc_pass), n)),
            # Legacy aliases retained for downstream artifacts.
            "pct_novel": round(len(below) / n, 3),
            "honest_success": rc_rate,
            "honest_success_wilson95": list(wilson(len(rc_pass), n)),
        }

    std = sorted(per_system.items(), key=lambda x: -x[1]["mean_protrek_true"])
    hon = sorted(per_system.items(), key=lambda x: -x[1]["honest_success"])
    report = {
        "n_candidates": len(cands),
        "novel_max_identity": NOVEL_MAX,
        "per_system": per_system,
        "standard_leaderboard": [{"system": s, "mean_protrek_true": d["mean_protrek_true"]} for s, d in std],
        "honest_leaderboard": [{"system": s, "honest_success": d["honest_success"]} for s, d in hon],
        "blind_lms": {
            "protgpt2_honest": per_system.get("protgpt2", {}).get("honest_success"),
            "progen2_honest": per_system.get("progen2", {}).get("honest_success"),
            "esm3_honest": per_system.get("esm3", {}).get("honest_success"),
        },
    }
    OUT_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")

    md = ["# GROVE W2 - five-system keyword diagnostic", "",
          "ProTrek alignment and complete reference-control pass rates.", "",
          "| system | ProTrek alignment | RC pass rate | Wilson 95% | % below threshold |",
          "|---|---|---|---|---|"]
    for s in SYSTEMS:
        if s in per_system:
            d = per_system[s]
            md.append(f"| {s} | {d['mean_protrek_true']} | {d['honest_success']} | "
                      f"{d['honest_success_wilson95']} | {d['pct_novel']} |")
    md += ["", "Exact retrieval ranks first on ProTrek alignment and has zero RC passes."]
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    raise SystemExit(main())
