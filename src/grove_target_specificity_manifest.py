"""Build scorer inputs for target-specificity matrix diagnostics.

The target-specificity experiment asks whether a generated sequence ranks its
own function text above other same-task function texts. This script writes the
candidate and text manifests needed for a ProTrek/ProteinCLAP matrix pass. It
does not compute scores locally.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
HUMAN = ROOT / "to_human"

OUT_CAND = PROC / "grove_target_specificity_candidates.csv"
OUT_TEXT = PROC / "grove_target_specificity_texts.csv"
OUT_JSON = PROC / "grove_target_specificity_manifest.json"
OUT_MD = HUMAN / "grove_target_specificity_manifest.md"

TASKS = {
    "keyword_w2": {
        "candidates": PROC / "grove_w2_candidates_5sys.csv",
        "system_default": "",
        "resp_field": "",
    },
    "keyword_w2_esm3_cond": {
        "candidates": PROC / "grove_esm3_cond_cands.csv",
        "system_default": "esm3_cond",
        "resp_field": "",
        "task_alias": "keyword_w2",
    },
    "keyword_rerank": {
        "candidates": PROC / "grove_w3_candidates.csv",
        "system_default": "cfpgen_rerank",
        "resp_field": "resp_idx",
    },
    "description_rerank": {
        "candidates": PROC / "grove_w3_prodva_candidates.csv",
        "system_default": "prodva_rerank",
        "resp_field": "response_idx",
    },
}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    candidates: list[dict[str, str]] = []
    texts_by_key: dict[tuple[str, str], str] = {}
    for task, cfg in TASKS.items():
        if not cfg["candidates"].exists():
            continue
        task_name = str(cfg.get("task_alias") or task)
        for row in read_rows(cfg["candidates"]):
            spec_id = row["spec_id"]
            function_text = row["function_text"]
            texts_by_key.setdefault((task_name, spec_id), function_text)
            candidates.append({
                "task": task_name,
                "spec_id": spec_id,
                "cand_id": row["cand_id"],
                "system": row.get("system") or str(cfg["system_default"]),
                "seq": row["seq"],
                "resp_idx": row.get(cfg["resp_field"], ""),
            })

    texts = [
        {"task": task, "spec_id": spec_id, "function_text": text}
        for (task, spec_id), text in sorted(texts_by_key.items())
    ]

    PROC.mkdir(parents=True, exist_ok=True)
    HUMAN.mkdir(parents=True, exist_ok=True)
    with OUT_CAND.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["task", "spec_id", "cand_id", "system", "seq", "resp_idx"])
        writer.writeheader()
        writer.writerows(candidates)
    with OUT_TEXT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["task", "spec_id", "function_text"])
        writer.writeheader()
        writer.writerows(texts)

    cand_counts = Counter(row["task"] for row in candidates)
    text_counts = Counter(row["task"] for row in texts)
    matrix_pairs = {
        task: cand_counts[task] * text_counts[task]
        for task in sorted(text_counts)
    }
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "candidate_manifest": str(OUT_CAND.relative_to(ROOT)),
        "text_manifest": str(OUT_TEXT.relative_to(ROOT)),
        "candidate_counts": dict(cand_counts),
        "text_counts": dict(text_counts),
        "same_task_matrix_pairs": matrix_pairs,
        "metrics_after_scoring": [
            "rank(f_i | y_i)",
            "MRR",
            "Recall@1",
            "Recall@5",
            "s(y_i, f_i) - max_{j != i} s(y_i, f_j)",
        ],
        "claim_boundary": (
            "Manifest only. The current local environment cannot run ProTrek or "
            "ProteinCLAP scoring; do not report target-specificity metrics until "
            "the score matrix exists."
        ),
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    lines = [
        "# GROVE Target-Specificity Matrix Manifest",
        "",
        f"Generated: {summary['generated_at']}",
        "",
        "| task | candidates | function texts | matrix pairs |",
        "|---|---:|---:|---:|",
    ]
    for task in sorted(text_counts):
        lines.append(f"| {task} | {cand_counts[task]} | {text_counts[task]} | {matrix_pairs[task]} |")
    lines += [
        "",
        "After ProTrek or ProteinCLAP matrix scoring, compute MRR, Recall@1/5, and the true-target margin against all other same-task function texts.",
        "",
        f"- Candidate manifest: `{OUT_CAND.relative_to(ROOT)}`",
        f"- Text manifest: `{OUT_TEXT.relative_to(ROOT)}`",
        f"- Summary JSON: `{OUT_JSON.relative_to(ROOT)}`",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
