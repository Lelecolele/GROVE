#!/usr/bin/env python3
"""Interval estimators shared by the GROVE Figure 2 and Figure 3 generators.

Both figures report proportions and paired means over the same retained
artifacts, so the interval logic lives here rather than being duplicated per
figure. Plotting style stays inside each generator.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

BOOTSTRAP_SAMPLES = 20_000
Z_95 = 1.959963984540054


def passage_count(rate: float, n: int) -> int:
    """Recover the integer numerator behind a published pass rate."""
    count = int(round(rate * n))
    if abs(count / n - rate) > 5e-4:
        raise ValueError(f"Rate {rate} is incompatible with an integer count over n={n}")
    return count


def wilson_interval(count: int, n: int, z: float = Z_95) -> list[float]:
    proportion = count / n
    denominator = 1.0 + z**2 / n
    center = (proportion + z**2 / (2.0 * n)) / denominator
    radius = (
        z
        * np.sqrt(proportion * (1.0 - proportion) / n + z**2 / (4.0 * n**2))
        / denominator
    )
    return [float(max(0.0, center - radius)), float(min(1.0, center + radius))]


def load_paired_scores(
    path: Path,
    *,
    retrieval_prefix: str,
    generator_prefix: str,
    expected_n: int,
) -> tuple[np.ndarray, dict[str, int]]:
    """Return one retrieval/generator score pair per shared specification.

    Rows that belong to only one system are outside the paired comparison and
    are reported in the audit dict rather than silently dropped.
    """
    retrieval: dict[str, float] = {}
    generator: dict[str, float] = {}
    total_rows = 0
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            total_rows += 1
            candidate_id = row["cand_id"]
            if candidate_id.startswith(retrieval_prefix):
                spec_id = candidate_id[len(retrieval_prefix) :]
                destination = retrieval
            elif candidate_id.startswith(generator_prefix):
                spec_id = candidate_id[len(generator_prefix) :]
                destination = generator
            else:
                continue
            if row.get("err"):
                raise ValueError(f"Scoring error for {candidate_id}: {row['err']}")
            if spec_id in destination:
                raise ValueError(f"Duplicate score for specification {spec_id}")
            destination[spec_id] = float(row["protrek_true"])

    matched_ids = sorted(set(retrieval) & set(generator))
    if len(matched_ids) != expected_n:
        raise ValueError(
            f"Expected {expected_n} paired specifications in {path.name}; "
            f"found {len(matched_ids)}"
        )
    audit = {
        "csv_rows": total_rows,
        "retrieval_rows": len(retrieval),
        "generator_rows": len(generator),
        "paired_rows_used": len(matched_ids),
        "retrieval_only_rows": len(set(retrieval) - set(generator)),
        "generator_only_rows": len(set(generator) - set(retrieval)),
    }
    pairs = np.asarray(
        [[retrieval[spec_id], generator[spec_id]] for spec_id in matched_ids],
        dtype=float,
    )
    return pairs, audit


def paired_bootstrap_ci(
    paired_scores: np.ndarray, *, seed: int
) -> tuple[list[list[float]], list[float]]:
    """Percentile intervals for both paired means and their mean difference.

    The resampling unit is the specification, so the retrieval and generator
    scores for a specification always move together.
    """
    rng = np.random.Generator(np.random.PCG64(seed))
    n = paired_scores.shape[0]
    means = np.empty((BOOTSTRAP_SAMPLES, 2), dtype=float)
    deltas = np.empty(BOOTSTRAP_SAMPLES, dtype=float)
    batch_size = 1_000
    for start in range(0, BOOTSTRAP_SAMPLES, batch_size):
        stop = min(start + batch_size, BOOTSTRAP_SAMPLES)
        indices = rng.integers(0, n, size=(stop - start, n))
        sampled = paired_scores[indices]
        means[start:stop] = sampled.mean(axis=1)
        deltas[start:stop] = (sampled[:, :, 0] - sampled[:, :, 1]).mean(axis=1)
    mean_bounds = np.quantile(means, [0.025, 0.975], axis=0)
    delta_bounds = np.quantile(deltas, [0.025, 0.975])
    return (
        [
            [float(mean_bounds[0, 0]), float(mean_bounds[1, 0])],
            [float(mean_bounds[0, 1]), float(mean_bounds[1, 1])],
        ],
        [float(delta_bounds[0]), float(delta_bounds[1])],
    )


def asymmetric_error(values, intervals) -> np.ndarray:
    """Convert absolute interval bounds into matplotlib's (2, N) error format."""
    return np.asarray(
        [
            [value - interval[0] for value, interval in zip(values, intervals)],
            [interval[1] - value for value, interval in zip(values, intervals)],
        ]
    )
