#!/usr/bin/env python
"""Score GROVE candidates with ProteinDT / ProteinCLAP as a held-out scorer.

This script is intended for the A40 box. It reads
`grove_cross_scorer_manifest.csv` and writes `grove_cross_scorer_scores.csv`.

Required external assets on the remote box:
  - ProteinDT repo, e.g. /path/to/grove/ProteinDT
  - ProteinDT pretrained folder containing:
      protein_model.pth, text_model.pth, protein2latent_model.pth,
      text2latent_model.pth

The script does not select candidates and does not edit paper files. It only
computes independent protein-text similarity scores for positive and negative
texts so `src/grove_cross_scorer_robustness.py` can analyze them locally.
"""
from __future__ import annotations

from grove_paths import configured_path
import csv
import os
import re
import sys
from pathlib import Path

import torch
import torch.nn as nn
from transformers import AutoModel, AutoTokenizer, BertModel, BertTokenizer

ROOT = Path(os.environ.get("GROVE_ROOT", configured_path("/path/to/grove")))
PROTEINDT_REPO = Path(os.environ.get("PROTEINDT_REPO", ROOT / "ProteinDT"))
PRETRAINED = Path(os.environ.get("PROTEINDT_PRETRAINED", configured_path("/path/to/weights/proteindt")))
MANIFEST = Path(os.environ.get("GROVE_CROSS_SCORER_MANIFEST", ROOT / "grove_cross_scorer_manifest.csv"))
OUT = Path(os.environ.get("GROVE_CROSS_SCORER_OUT", ROOT / "grove_cross_scorer_scores.csv"))
BATCH_SIZE = int(os.environ.get("GROVE_CROSS_SCORER_BATCH", "8"))
PROTEIN_BACKBONE = os.environ.get("PROTEINDT_PROTEIN_BACKBONE", "ProtBERT_BFD")
PROTEIN_MAX_LEN = int(os.environ.get("PROTEINDT_PROTEIN_MAX_LEN", "512"))
TEXT_MAX_LEN = int(os.environ.get("PROTEINDT_TEXT_MAX_LEN", "512"))
SSL_EMB_DIM = int(os.environ.get("PROTEINDT_SSL_EMB_DIM", "256"))
NORMALIZE = os.environ.get("PROTEINDT_NORMALIZE", "0") == "1"

sys.path.insert(0, str(PROTEINDT_REPO))
os.environ.setdefault("HF_HOME", configured_path("/path/to/hf_cache"))


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_state(module: torch.nn.Module, path: Path) -> None:
    print(f"[proteindt] loading {path}", flush=True)
    state = torch.load(path, map_location="cpu")
    missing, unexpected = module.load_state_dict(state, strict=False)
    if missing:
        print(f"[proteindt] missing keys while loading {path.name}: {len(missing)}", flush=True)
    if unexpected:
        print(f"[proteindt] unexpected keys while loading {path.name}: {len(unexpected)}", flush=True)


def clean_protein(seq: str) -> str:
    return " ".join(re.sub(r"[UZOB]", "X", seq))


def load_model(device: torch.device):
    if PROTEIN_BACKBONE == "ProtBERT":
        protein_card = "Rostlab/prot_bert"
    elif PROTEIN_BACKBONE == "ProtBERT_BFD":
        protein_card = "Rostlab/prot_bert_bfd"
    else:
        raise ValueError(f"Unsupported PROTEINDT_PROTEIN_BACKBONE={PROTEIN_BACKBONE}")

    print(f"[proteindt] backbone={PROTEIN_BACKBONE} pretrained={PRETRAINED}", flush=True)
    protein_tokenizer = BertTokenizer.from_pretrained(protein_card, do_lower_case=False)
    protein_model = BertModel.from_pretrained(protein_card)
    text_tokenizer = AutoTokenizer.from_pretrained("allenai/scibert_scivocab_uncased")
    text_model = AutoModel.from_pretrained("allenai/scibert_scivocab_uncased")

    protein2latent = nn.Linear(1024, SSL_EMB_DIM)
    text2latent = nn.Linear(768, SSL_EMB_DIM)
    load_state(protein_model, PRETRAINED / "protein_model.pth")
    load_state(text_model, PRETRAINED / "text_model.pth")
    load_state(protein2latent, PRETRAINED / "protein2latent_model.pth")
    load_state(text2latent, PRETRAINED / "text2latent_model.pth")

    protein_model.eval().to(device)
    text_model.eval().to(device)
    protein2latent.eval().to(device)
    text2latent.eval().to(device)
    return protein_tokenizer, protein_model, text_tokenizer, text_model, protein2latent, text2latent


@torch.no_grad()
def protein_repr(batch: list[dict[str, str]], tokenizer, model, projector, device: torch.device) -> torch.Tensor:
    seqs = [clean_protein(row["seq"]) for row in batch]
    tokens = tokenizer(seqs, truncation=True, max_length=PROTEIN_MAX_LEN, padding="max_length", return_tensors="pt")
    tokens = {k: v.to(device) for k, v in tokens.items()}
    output = model(**tokens)
    reprs = projector(output["pooler_output"])
    return torch.nn.functional.normalize(reprs, dim=-1) if NORMALIZE else reprs


@torch.no_grad()
def encode_texts(texts: list[str], tokenizer, model, projector, device: torch.device) -> dict[str, torch.Tensor]:
    out: dict[str, torch.Tensor] = {}
    for start in range(0, len(texts), BATCH_SIZE):
        batch = texts[start:start + BATCH_SIZE]
        tokens = tokenizer(batch, truncation=True, max_length=TEXT_MAX_LEN, padding="max_length", return_tensors="pt")
        tokens = {k: v.to(device) for k, v in tokens.items()}
        output = model(**tokens)
        reprs = projector(output["pooler_output"])
        if NORMALIZE:
            reprs = torch.nn.functional.normalize(reprs, dim=-1)
        for text, repr_ in zip(batch, reprs):
            out[text] = repr_.detach()
        print(f"[proteindt] encoded text {min(start + BATCH_SIZE, len(texts))}/{len(texts)}", flush=True)
    return out


def score_pair(seq_repr: torch.Tensor, text_repr: torch.Tensor) -> float:
    return float((seq_repr * text_repr).sum().detach().cpu().item())


def main() -> int:
    if not MANIFEST.exists():
        raise FileNotFoundError(MANIFEST)
    if not PRETRAINED.exists():
        raise FileNotFoundError(PRETRAINED)
    if not PROTEINDT_REPO.exists():
        raise FileNotFoundError(PROTEINDT_REPO)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[proteindt] device={device} batch={BATCH_SIZE}", flush=True)
    rows = read_rows(MANIFEST)
    print(f"[proteindt] manifest rows={len(rows)}", flush=True)
    protein_tokenizer, protein_model, text_tokenizer, text_model, protein2latent, text2latent = load_model(device)

    unique_texts = sorted({row["positive_text"] for row in rows} | {row["negative_text"] for row in rows})
    text_repr = encode_texts(unique_texts, text_tokenizer, text_model, text2latent, device)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["scorer", "task", "spec_id", "cand_id", "score_pos", "score_neg", "score_margin", "err"])
        handle.flush()
        for start in range(0, len(rows), BATCH_SIZE):
            batch = rows[start:start + BATCH_SIZE]
            try:
                seq_repr = protein_repr(batch, protein_tokenizer, protein_model, protein2latent, device)
                for idx, row in enumerate(batch):
                    pos = score_pair(seq_repr[idx], text_repr[row["positive_text"]])
                    neg = score_pair(seq_repr[idx], text_repr[row["negative_text"]])
                    writer.writerow([
                        "ProteinDT-ProteinCLAP",
                        row["task"],
                        row["spec_id"],
                        row["cand_id"],
                        round(pos, 6),
                        round(neg, 6),
                        round(pos - neg, 6),
                        "",
                    ])
            except Exception as exc:  # noqa: BLE001
                for row in batch:
                    writer.writerow([
                        "ProteinDT-ProteinCLAP",
                        row["task"],
                        row["spec_id"],
                        row["cand_id"],
                        "",
                        "",
                        "",
                        str(exc)[:180],
                    ])
            handle.flush()
            print(f"[proteindt] scored {min(start + BATCH_SIZE, len(rows))}/{len(rows)}", flush=True)
    print(f"[proteindt] wrote {OUT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
