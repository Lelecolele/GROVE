#!/usr/bin/env python
"""GROVE W1 axis C (designability): fold every subset candidate with ESMFold and
record mean pLDDT + pTM + finiteness. Run in the grove env via run_gpu.sh.
Per-sequence try/except so one bad candidate cannot abort the batch.
"""
from grove_paths import configured_path
import os, csv, time
os.environ.setdefault("HF_HOME", configured_path("/path/to/hf_cache"))

import torch
from transformers import AutoTokenizer, EsmForProteinFolding

IN = os.environ.get("GROVE_IN", configured_path("/path/to/grove/grove_w1_subset.csv"))
OUT = os.environ.get("GROVE_OUT", configured_path("/path/to/logs/grove_w1_fold_scores.csv"))


def main():
    dev = "cuda"
    tok = AutoTokenizer.from_pretrained("facebook/esmfold_v1")
    model = EsmForProteinFolding.from_pretrained("facebook/esmfold_v1").to(dev)
    model.esm = model.esm.float()
    model.trunk.set_chunk_size(64)
    model.eval()
    rows = list(csv.DictReader(open(IN, encoding="utf-8")))
    shard = os.environ.get("GROVE_SHARD")  # e.g. "0/3" -> rows where idx %% 3 == 0
    if shard:
        si, sn = (int(x) for x in shard.split("/"))
        rows = [r for k, r in enumerate(rows) if k % sn == si]
    print(f"loaded {len(rows)} candidates (shard={shard})", flush=True)
    out = open(OUT, "w", newline="", encoding="utf-8")
    w = csv.writer(out)
    w.writerow(["cand_id", "plddt_mean", "ptm", "fold_finite", "fold_ok", "err"])
    out.flush()
    t0 = time.time()
    for i, r in enumerate(rows):
        cid, seq = r["cand_id"], r["seq"]
        try:
            ids = tok([seq], return_tensors="pt", add_special_tokens=False)["input_ids"].to(dev)
            with torch.no_grad():
                o = model(ids)
            plddt = o["plddt"] if isinstance(o, dict) else o.plddt
            ptm = o.get("ptm") if isinstance(o, dict) else getattr(o, "ptm", None)
            fin = bool(torch.isfinite(plddt.float()).all().item())
            w.writerow([cid, round(float(plddt.float().mean().item()), 4),
                        round(float(ptm.float().mean().item()), 4) if ptm is not None else "",
                        int(fin), 1, ""])
        except Exception as e:  # noqa: BLE001
            w.writerow([cid, "", "", 0, 0, str(e)[:140]])
        out.flush()
        if (i + 1) % 10 == 0:
            print(f"folded {i+1}/{len(rows)}  ({(time.time()-t0)/(i+1):.1f}s/seq)", flush=True)
    out.close()
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
