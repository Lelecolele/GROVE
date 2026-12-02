#!/usr/bin/env python
"""GROVE W1 axes B (text-protein alignment) and E (negative-control margin):
for every subset candidate compute ProTrek(seq, true function) and
ProTrek(seq, negative function); margin = true - neg. Run in the protrek env via
run_protrek.sh (pass this script by absolute path).
"""
from grove_paths import configured_path
import os, sys, csv
sys.path.insert(0, configured_path("/path/to/grove/ProTrek"))
os.environ.setdefault("HF_HOME", configured_path("/path/to/hf_cache"))

import torch
from model.ProTrek.protrek_trimodal_model import ProTrekTrimodalModel

W = configured_path("/path/to/grove/ProTrek/weights/ProTrek_650M")
CONFIG = {
    "protein_config": f"{W}/esm2_t33_650M_UR50D",
    "text_config": f"{W}/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext",
    "structure_config": f"{W}/foldseek_t30_150M",
    "from_checkpoint": f"{W}/ProTrek_650M.pt",
}
IN = os.environ.get("GROVE_IN", configured_path("/path/to/grove/grove_w1_subset.csv"))
OUT = os.environ.get("GROVE_OUT", configured_path("/path/to/logs/grove_w1_protrek_scores.csv"))


def main():
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model = ProTrekTrimodalModel(**CONFIG).eval().to(dev)
    rows = list(csv.DictReader(open(IN, encoding="utf-8")))
    print(f"loaded {len(rows)} candidates", flush=True)
    out = open(OUT, "w", newline="", encoding="utf-8")
    w = csv.writer(out)
    w.writerow(["cand_id", "protrek_true", "protrek_neg", "protrek_margin", "err"])
    out.flush()
    for i, r in enumerate(rows):
        cid = r["cand_id"]
        try:
            with torch.no_grad():
                s = model.get_protein_repr([r["seq"]])
                t_true = model.get_text_repr([r["function_text"]])
                s_true = (s @ t_true.T / model.temperature).item()
                if r.get("negative_text"):
                    t_neg = model.get_text_repr([r["negative_text"]])
                    s_neg = (s @ t_neg.T / model.temperature).item()
                else:
                    s_neg = ""
            margin = round(s_true - s_neg, 4) if s_neg != "" else ""
            w.writerow([cid, round(s_true, 4), round(s_neg, 4) if s_neg != "" else "", margin, ""])
        except Exception as e:  # noqa: BLE001
            w.writerow([cid, "", "", "", str(e)[:140]])
        out.flush()
        if (i + 1) % 20 == 0:
            print(f"protrek {i+1}/{len(rows)}", flush=True)
    out.close()
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
