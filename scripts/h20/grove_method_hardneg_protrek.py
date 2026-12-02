#!/usr/bin/env python
"""Score GROVE proposed semantic hard negatives with ProTrek on the A40 box.

Inputs are copied to /path/to/grove before running:
  - grove_method_hard_negatives_manifest.csv
  - grove_w3_candidates.csv
  - grove_w3_prodva_candidates.csv

Output:
  - grove_method_hard_negative_protrek_scores.csv

This script only scores candidate sequence vs proposed hard-negative text. It
does not recompute policies or edit the paper.
"""
from __future__ import annotations

from grove_paths import configured_path
import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, configured_path("/path/to/grove/ProTrek"))
os.environ.setdefault("HF_HOME", configured_path("/path/to/hf_cache"))

import torch
from model.ProTrek.protrek_trimodal_model import ProTrekTrimodalModel

ROOT = Path(os.environ.get("GROVE_ROOT", configured_path("/path/to/grove")))
MANIFEST = Path(os.environ.get("GROVE_HARD_MANIFEST", ROOT / "grove_method_hard_negatives_manifest.csv"))
KW_CANDIDATES = Path(os.environ.get("GROVE_KW_CANDIDATES", ROOT / "grove_w3_candidates.csv"))
DESC_CANDIDATES = Path(os.environ.get("GROVE_DESC_CANDIDATES", ROOT / "grove_w3_prodva_candidates.csv"))
OUT = Path(os.environ.get("GROVE_OUT", ROOT / "grove_method_hard_negative_protrek_scores.csv"))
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


def load_manifest() -> dict[tuple[str, str], dict[str, str]]:
    rows = read_rows(MANIFEST)
    return {(row["task"], row["spec_id"]): row for row in rows}


def candidate_rows(manifest: dict[tuple[str, str], dict[str, str]]) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    for task, path in (("keyword_cfpgen", KW_CANDIDATES), ("description_prodva", DESC_CANDIDATES)):
        for row in read_rows(path):
            key = (task, row["spec_id"])
            if key not in manifest:
                continue
            m = manifest[key]
            out.append({
                "task": task,
                "spec_id": row["spec_id"],
                "cand_id": row["cand_id"],
                "seq": row["seq"],
                "positive_text": m["positive_text"],
                "proposed_hard_negative_spec_id": m["proposed_hard_negative_spec_id"],
                "proposed_hard_negative_text": m["proposed_hard_negative_text"],
            })
    return out


def main() -> None:
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"[hardneg] device={dev}", flush=True)
    model = ProTrekTrimodalModel(**CONFIG).eval().to(dev)
    manifest = load_manifest()
    rows = candidate_rows(manifest)
    print(f"[hardneg] manifest_specs={len(manifest)} candidates={len(rows)} batch={BATCH_SIZE}", flush=True)

    unique_texts = sorted({row["proposed_hard_negative_text"] for row in rows})
    text_repr = {}
    with torch.no_grad():
        for i, text in enumerate(unique_texts):
            text_repr[text] = model.get_text_repr([text]).to(dev)
            if (i + 1) % 50 == 0:
                print(f"[hardneg] text {i+1}/{len(unique_texts)}", flush=True)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "task",
            "spec_id",
            "cand_id",
            "proposed_hard_negative_spec_id",
            "hard_negative_protrek",
            "err",
        ])
        handle.flush()
        with torch.no_grad():
            for start in range(0, len(rows), BATCH_SIZE):
                batch = rows[start:start + BATCH_SIZE]
                try:
                    seqs = [row["seq"][:2048] for row in batch]
                    seq_repr = model.get_protein_repr(seqs, batch_size=BATCH_SIZE).to(dev)
                    for idx, row in enumerate(batch):
                        t = text_repr[row["proposed_hard_negative_text"]]
                        score = (seq_repr[idx:idx + 1] @ t.T / model.temperature).item()
                        writer.writerow([
                            row["task"],
                            row["spec_id"],
                            row["cand_id"],
                            row["proposed_hard_negative_spec_id"],
                            round(score, 4),
                            "",
                        ])
                except Exception as exc:  # noqa: BLE001
                    for row in batch:
                        writer.writerow([
                            row["task"],
                            row["spec_id"],
                            row["cand_id"],
                            row["proposed_hard_negative_spec_id"],
                            "",
                            str(exc)[:180],
                        ])
                handle.flush()
                print(f"[hardneg] scored {min(start + BATCH_SIZE, len(rows))}/{len(rows)}", flush=True)
    print(f"[hardneg] wrote {OUT}", flush=True)


if __name__ == "__main__":
    main()
