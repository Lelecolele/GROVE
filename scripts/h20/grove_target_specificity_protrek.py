#!/usr/bin/env python
"""Compute ProTrek target-specificity matrix metrics on A40.

Inputs:
  GROVE_CANDIDATES: task,spec_id,cand_id,system,seq,resp_idx
  GROVE_TEXTS: task,spec_id,function_text

Outputs:
  GROVE_OUT_CSV: per-candidate rank/MRR/Recall/margin records
  GROVE_OUT_JSON: per-task/per-system summary
"""
from __future__ import annotations

from grove_paths import configured_path
import csv
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, configured_path("/path/to/grove/ProTrek"))
os.environ.setdefault("HF_HOME", configured_path("/path/to/hf_cache"))

import torch
from model.ProTrek.protrek_trimodal_model import ProTrekTrimodalModel

CANDIDATES = Path(os.environ.get("GROVE_CANDIDATES", configured_path("/path/to/grove/grove_target_specificity_candidates.csv")))
TEXTS = Path(os.environ.get("GROVE_TEXTS", configured_path("/path/to/grove/grove_target_specificity_texts.csv")))
OUT_CSV = Path(os.environ.get("GROVE_OUT_CSV", configured_path("/path/to/logs/grove_target_specificity_protrek.csv")))
OUT_JSON = Path(os.environ.get("GROVE_OUT_JSON", configured_path("/path/to/logs/grove_target_specificity_protrek_summary.json")))
BATCH_SIZE = int(os.environ.get("GROVE_BATCH_SIZE", "4"))

W = configured_path("/path/to/grove/ProTrek/weights/ProTrek_650M")
CONFIG = {
    "protein_config": f"{W}/esm2_t33_650M_UR50D",
    "text_config": f"{W}/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext",
    "structure_config": f"{W}/foldseek_t30_150M",
    "from_checkpoint": f"{W}/ProTrek_650M.pt",
}


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def mean(values: list[float]) -> float | None:
    return round(sum(values) / len(values), 4) if values else None


def summarize(rows: list[dict[str, object]]) -> dict[str, object]:
    out: dict[str, object] = {}
    groups: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        groups[(str(row["task"]), str(row["system"]))].append(row)
    for (task, system), members in sorted(groups.items()):
        n = len(members)
        out[f"{task}/{system}"] = {
            "task": task,
            "system": system,
            "n": n,
            "mrr": mean([float(row["reciprocal_rank"]) for row in members]),
            "recall_at_1": round(sum(1 for row in members if int(row["rank"]) <= 1) / n, 4) if n else None,
            "recall_at_5": round(sum(1 for row in members if int(row["rank"]) <= 5) / n, 4) if n else None,
            "mean_true_vs_max_other_margin": mean([float(row["true_vs_max_other_margin"]) for row in members]),
            "median_rank": sorted(int(row["rank"]) for row in members)[n // 2] if n else None,
        }
    return out


def main() -> int:
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[target_specificity] device={dev}", flush=True)
    print(f"[target_specificity] candidates={CANDIDATES} texts={TEXTS}", flush=True)
    model = ProTrekTrimodalModel(**CONFIG).eval().to(dev)
    candidates = read_rows(CANDIDATES)
    texts = read_rows(TEXTS)
    texts_by_task: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in texts:
        texts_by_task[row["task"]].append(row)
    for task in texts_by_task:
        texts_by_task[task].sort(key=lambda row: int(row["spec_id"]))

    text_repr_by_task: dict[str, torch.Tensor] = {}
    text_spec_by_task: dict[str, list[str]] = {}
    with torch.no_grad():
        for task, task_texts in sorted(texts_by_task.items()):
            reps = []
            for idx, row in enumerate(task_texts):
                reps.append(model.get_text_repr([row["function_text"]]).to(dev))
                if (idx + 1) % 50 == 0:
                    print(f"[target_specificity] text {task} {idx+1}/{len(task_texts)}", flush=True)
            text_repr_by_task[task] = torch.cat(reps, dim=0)
            text_spec_by_task[task] = [row["spec_id"] for row in task_texts]

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, object]] = []
    with OUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        fieldnames = [
            "task",
            "system",
            "spec_id",
            "cand_id",
            "rank",
            "reciprocal_rank",
            "recall_at_1",
            "recall_at_5",
            "true_score",
            "max_other_score",
            "true_vs_max_other_margin",
            "err",
        ]
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        handle.flush()
        with torch.no_grad():
            for start in range(0, len(candidates), BATCH_SIZE):
                batch = candidates[start:start + BATCH_SIZE]
                try:
                    seq_repr = model.get_protein_repr([row["seq"][:2048] for row in batch], batch_size=BATCH_SIZE).to(dev)
                    for idx, row in enumerate(batch):
                        task = row["task"]
                        specs = text_spec_by_task[task]
                        text_repr = text_repr_by_task[task]
                        scores = (seq_repr[idx:idx + 1] @ text_repr.T / model.temperature).squeeze(0)
                        target_idx = specs.index(row["spec_id"])
                        true_score = float(scores[target_idx].item())
                        higher = int((scores > scores[target_idx]).sum().item())
                        rank = higher + 1
                        if len(specs) > 1:
                            mask = torch.ones(len(specs), dtype=torch.bool, device=scores.device)
                            mask[target_idx] = False
                            max_other = float(scores[mask].max().item())
                        else:
                            max_other = float("nan")
                        rec = {
                            "task": task,
                            "system": row.get("system") or "unknown",
                            "spec_id": row["spec_id"],
                            "cand_id": row["cand_id"],
                            "rank": rank,
                            "reciprocal_rank": round(1.0 / rank, 6),
                            "recall_at_1": int(rank <= 1),
                            "recall_at_5": int(rank <= 5),
                            "true_score": round(true_score, 4),
                            "max_other_score": round(max_other, 4),
                            "true_vs_max_other_margin": round(true_score - max_other, 4),
                            "err": "",
                        }
                        records.append(rec)
                        writer.writerow(rec)
                except Exception as exc:  # noqa: BLE001
                    for row in batch:
                        rec = {
                            "task": row.get("task", ""),
                            "system": row.get("system", "unknown") or "unknown",
                            "spec_id": row.get("spec_id", ""),
                            "cand_id": row.get("cand_id", ""),
                            "rank": "",
                            "reciprocal_rank": "",
                            "recall_at_1": "",
                            "recall_at_5": "",
                            "true_score": "",
                            "max_other_score": "",
                            "true_vs_max_other_margin": "",
                            "err": str(exc)[:180],
                        }
                        writer.writerow(rec)
                handle.flush()
                print(f"[target_specificity] scored {min(start + BATCH_SIZE, len(candidates))}/{len(candidates)}", flush=True)

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "candidate_rows": len(candidates),
        "text_rows": len(texts),
        "per_group": summarize(records),
    }
    OUT_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[target_specificity] wrote {OUT_CSV} and {OUT_JSON}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
