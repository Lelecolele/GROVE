#!/usr/bin/env python
"""Matched ESM3 audit for full RC and target specificity.

This audit corrects the archived paired proxy by applying the manuscript's
sequence-usability term. It also restricts target-ranking results to the same
210 specifications in the conditioned and unconditioned systems.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import random
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = PROC / "grove_esm3_conditioned_matched_audit.json"
SEED = 20260722
BOOTSTRAP_RESAMPLES = 10_000
CANONICAL = set("ACDEFGHIKLMNPQRSTVWY")


def read_csv(name: str) -> list[dict[str, str]]:
    with (PROC / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def percentile(values: list[float], q: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * q
    low = math.floor(position)
    high = math.ceil(position)
    if low == high:
        return ordered[low]
    return ordered[low] * (high - position) + ordered[high] * (position - low)


def bootstrap_ci(deltas: list[float], seed: int) -> list[float]:
    rng = random.Random(seed)
    n = len(deltas)
    draws = [
        sum(deltas[rng.randrange(n)] for _ in range(n)) / n
        for _ in range(BOOTSTRAP_RESAMPLES)
    ]
    return [percentile(draws, 0.025), percentile(draws, 0.975)]


def exact_sign_p(wins: int, losses: int) -> float:
    discordant = wins + losses
    if discordant == 0:
        return 1.0
    tail = sum(
        math.comb(discordant, k) for k in range(min(wins, losses) + 1)
    ) / (2**discordant)
    return min(1.0, 2.0 * tail)


def usable(sequence: str) -> bool:
    return 40 <= len(sequence) <= 400 and set(sequence) <= CANONICAL


def paired_summary(deltas: list[float], seed: int) -> dict[str, object]:
    wins = sum(delta > 0 for delta in deltas)
    losses = sum(delta < 0 for delta in deltas)
    return {
        "mean_delta": sum(deltas) / len(deltas),
        "bootstrap_95_ci": bootstrap_ci(deltas, seed),
        "wins": wins,
        "losses": losses,
        "ties": len(deltas) - wins - losses,
        "exact_two_sided_sign_p": exact_sign_p(wins, losses),
    }


def main() -> int:
    paired_name = "grove_esm3_conditioned_paired_rows.csv"
    base_name = "grove_w2_candidates_5sys.csv"
    cond_name = "grove_esm3_cond_cands.csv"
    target_name = "grove_target_specificity_protrek.csv"

    paired = read_csv(paired_name)
    base = {row["cand_id"]: row for row in read_csv(base_name)}
    conditioned = {row["cand_id"]: row for row in read_csv(cond_name)}

    rc_deltas: list[float] = []
    conditioned_passes = 0
    base_passes = 0
    invalid_base: list[str] = []
    for row in paired:
        cond_ok = usable(conditioned[row["conditioned_cand_id"]]["seq"])
        base_ok = usable(base[row["unconditional_cand_id"]]["seq"])
        if not base_ok:
            invalid_base.append(row["unconditional_cand_id"])
        cond_pass = int(row["conditioned_lc_proxy_pass"]) * int(cond_ok)
        base_pass = int(row["unconditional_lc_proxy_pass"]) * int(base_ok)
        conditioned_passes += cond_pass
        base_passes += base_pass
        rc_deltas.append(float(cond_pass - base_pass))

    target_rows = [
        row
        for row in read_csv(target_name)
        if row["system"] in {"esm3", "esm3_cond"} and not row["err"]
    ]
    target = {(row["system"], row["spec_id"]): row for row in target_rows}
    spec_ids = sorted(
        {key[1] for key in target if key[0] == "esm3_cond"}
        & {key[1] for key in target if key[0] == "esm3"},
        key=int,
    )
    if len(paired) != 210 or len(spec_ids) != 210:
        raise RuntimeError("Expected 210 matched specifications")

    cond_ranks = [int(target[("esm3_cond", spec_id)]["rank"]) for spec_id in spec_ids]
    base_ranks = [int(target[("esm3", spec_id)]["rank"]) for spec_id in spec_ids]
    rr_deltas = [1.0 / cond - 1.0 / base for cond, base in zip(cond_ranks, base_ranks)]
    r5_deltas = [int(cond <= 5) - int(base <= 5) for cond, base in zip(cond_ranks, base_ranks)]
    rank_deltas = [base - cond for cond, base in zip(cond_ranks, base_ranks)]

    inputs = [paired_name, base_name, cond_name, target_name]
    report = {
        "experiment": "matched conditioned vs unconditioned ESM3",
        "n_pairs": 210,
        "full_rc": {
            "definition": "usable sequence and positive margin and identity <= 0.5",
            "conditioned_rate": conditioned_passes / 210,
            "unconditioned_rate": base_passes / 210,
            "paired": paired_summary(rc_deltas, SEED),
            "invalid_unconditioned_candidate_ids": invalid_base,
        },
        "target_specificity": {
            "comparison_pool": "same 260 keyword texts",
            "conditioned": {
                "mrr": statistics.mean(1.0 / rank for rank in cond_ranks),
                "recall_at_5": statistics.mean(rank <= 5 for rank in cond_ranks),
                "median_rank": statistics.median(cond_ranks),
            },
            "unconditioned": {
                "mrr": statistics.mean(1.0 / rank for rank in base_ranks),
                "recall_at_5": statistics.mean(rank <= 5 for rank in base_ranks),
                "median_rank": statistics.median(base_ranks),
            },
            "paired_mrr": paired_summary(rr_deltas, SEED + 1),
            "paired_recall_at_5": paired_summary(r5_deltas, SEED + 2),
            "paired_rank_direction": paired_summary(rank_deltas, SEED + 3),
        },
        "bootstrap": {
            "resamples": BOOTSTRAP_RESAMPLES,
            "unit": "matched specification",
            "base_seed": SEED,
        },
        "inputs": {
            name: sha256(PROC / name)
            for name in inputs
        },
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
