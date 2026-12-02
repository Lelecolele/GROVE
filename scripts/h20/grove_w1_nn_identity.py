#!/usr/bin/env python
"""GROVE W1.1: nearest-neighbor (memorization) identity. For each subset
candidate, find its maximum sequence identity to any PDFBench reference protein
(MMseqs2 easy-search). High identity => the candidate may be 'succeeding' by
resembling a known natural protein rather than by genuine functional grounding -
the leakage signal we then correlate against ProTrek/pLDDT. Stdlib + mmseqs.
"""
from grove_paths import configured_path
import csv, os, subprocess
from collections import defaultdict

MMSEQS = configured_path("/path/to/tools/mmseqs/bin/mmseqs")
IN = os.environ.get("GROVE_IN", configured_path("/path/to/grove/grove_w1_subset.csv"))
REFS = configured_path("/path/to/grove/grove_w1_refs.fasta")
TMP = configured_path("/tmp/grove")
CAND = f"{TMP}/grove_w1_cand_nn.fasta"
RES = f"{TMP}/grove_w1_nn.m8"
OUT = os.environ.get("GROVE_OUT", configured_path("/path/to/logs/grove_w1_nn_identity.csv"))


def main():
    rows = list(csv.DictReader(open(IN, encoding="utf-8")))
    with open(CAND, "w") as f:
        for r in rows:
            f.write(f">{r['cand_id']}\n{r['seq']}\n")
    subprocess.run([MMSEQS, "easy-search", CAND, REFS, RES, f"{TMP}/grove_w1_nn_tmp",
                    "--format-output", "query,target,fident", "-s", "5.7",
                    "--max-seqs", "5", "-e", "10", "-v", "1"], check=True)
    best = {}
    with open(RES) as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 3:
                continue
            q, t, fid = parts[0], parts[1], float(parts[2])
            if q not in best or fid > best[q][1]:
                best[q] = (t, fid)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cand_id", "nearest_ref", "nearest_ref_identity"])
        for r in rows:
            t, fid = best.get(r["cand_id"], ("", 0.0))
            w.writerow([r["cand_id"], t, round(fid, 4)])
    print(f"DONE hits={len(best)}/{len(rows)} -> {OUT}", flush=True)


if __name__ == "__main__":
    main()
