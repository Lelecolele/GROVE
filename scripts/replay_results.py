"""Recompute the keyword comparison from released candidate-level tables.

No inference or reference search. Zero identity retains the original
no-returned-hit convention and is not proof of global novelty.
"""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
SYSTEMS = ("retrieval", "cfpgen", "esm3_cond", "esm3", "progen2", "protgpt2")
AA = frozenset("ACDEFGHIKLMNPQRSTVWY")


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def index_rows(records):
    result = {}
    for row in records:
        key = row["cand_id"]
        if key in result:
            raise ValueError(f"Duplicate candidate ID: {key}")
        result[key] = row
    return result


def number(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("Missing or nonfinite score")
    return result


def eligible(seq):
    return 40 <= len(seq) <= 400 and set(seq) <= AA


def compute():
    candidates = rows("grove_w2_candidates_5sys.csv")
    for row in rows("grove_esm3_cond_cands.csv"):
        row["system"] = "esm3_cond"
        candidates.append(row)
    index_rows(candidates)
    scores = index_rows([
        row for name in ("grove_w2_protrek_ext.csv", "grove_w2_progen2_protrek.csv",
                         "grove_w2_esm3_protrek.csv", "grove_esm3_cond_protrek.csv")
        for row in rows(name)
    ])
    neighbors = index_rows([
        row for name in ("grove_w2_nn_ext.csv", "grove_w2_progen2_nn.csv",
                         "grove_w2_esm3_nn.csv", "grove_esm3_cond_nn.csv")
        for row in rows(name)
    ])
    ranks = index_rows([row for row in rows("grove_target_specificity_protrek.csv")
                        if row["task"] == "keyword_w2"])
    result = {}
    for system in SYSTEMS:
        selected = [row for row in candidates if row["system"] == system]
        if not selected:
            raise ValueError(f"Empty system: {system}")
        margin, gate, rc, rr, r5 = [], [], [], [], []
        for row in selected:
            cid = row["cand_id"]
            score, neighbor, rank_row = scores[cid], neighbors[cid], ranks[cid]
            if score.get("err") or rank_row.get("err"):
                raise ValueError(f"Recorded scoring error: {cid}")
            rank = int(rank_row["rank"])
            if not 1 <= rank <= 260:
                raise ValueError(f"Rank outside the declared pool: {cid}")
            positive = number(score["protrek_margin"]) > 0
            identity = number(neighbor["nearest_ref_identity"])
            if not 0 <= identity <= 1:
                raise ValueError(f"Invalid reference identity: {cid}")
            passed = identity <= 0.5
            margin.append(positive)
            gate.append(passed)
            rc.append(eligible(row["seq"]) and positive and passed)
            rr.append(1 / rank)
            r5.append(rank <= 5)
        n = len(selected)
        result[system] = {"n": n, "margin_positive": sum(margin) / n,
                          "reference_gate": sum(gate) / n, "complete_rc": sum(rc) / n,
                          "mrr": sum(rr) / n, "recall_at_5": sum(r5) / n}
    return result


def main():
    result = compute()
    output = ROOT / "results"
    output.mkdir(exist_ok=True)
    (output / "keyword_results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("| System | N | Positive margin | Reference gate | Complete RC | MRR |")
    print("|---|---:|---:|---:|---:|---:|")
    for name, row in result.items():
        print(f"| {name} | {row['n']} | {row['margin_positive']:.3f} | "
              f"{row['reference_gate']:.3f} | {row['complete_rc']:.3f} | {row['mrr']:.3f} |")


if __name__ == "__main__":
    main()
