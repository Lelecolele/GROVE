#!/usr/bin/env python
"""Compute Pfam domain matches as supporting annotation evidence.

The scoring axis differs from the selection objective, but Pfam presence alone
is not evidence that the requested biological function is realized.

Env: GROVE_IN (selected CSV), GROVE_OUT (domain CSV), GROVE_HMMSCAN.
The pressed Pfam-A database is configured through GROVE_ASSET_ROOT.
"""
from grove_paths import configured_path
import csv, os, subprocess, tempfile

HMMSCAN = configured_path("/path/to/envs/grove/bin/hmmscan")
PFAM = configured_path("/path/to/datasets/pfam/Pfam-A.hmm")
IN = os.environ.get("GROVE_IN", configured_path("/path/to/grove/grove_w34_selected.csv"))
OUT = os.environ.get("GROVE_OUT", configured_path("/path/to/logs/grove_hmmer_kw.csv"))
TMP = configured_path("/tmp/grove")
EVALUE = os.environ.get("GROVE_EVALUE", "1e-5")


def main():
    rows = list(csv.DictReader(open(IN, encoding="utf-8")))
    fasta = os.path.join(TMP, "grove_hmmer_in.fasta")
    with open(fasta, "w") as f:
        for r in rows:
            f.write(f">{r['cand_id']}\n{r['seq']}\n")
    domtbl = os.path.join(TMP, "grove_hmmer.domtbl")
    # hmmscan: query sequences vs Pfam profile DB
    subprocess.run([HMMSCAN, "--cpu", "8", "-E", EVALUE, "--domE", EVALUE,
                    "--domtblout", domtbl, PFAM, fasta],
                   check=True, stdout=subprocess.DEVNULL)

    # parse domtbl: column 4 = query name (cand_id), column 1 = target (Pfam name)
    doms = {}
    with open(domtbl) as f:
        for line in f:
            if line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 4:
                continue
            pfam_name, query = parts[0], parts[3]
            doms.setdefault(query, set()).add(pfam_name)

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cand_id", "n_pfam_domains", "pfam_domains"])
        for r in rows:
            d = sorted(doms.get(r["cand_id"], set()))
            w.writerow([r["cand_id"], len(d), ";".join(d)])
    hit = sum(1 for r in rows if doms.get(r["cand_id"]))
    print(f"DONE: {hit}/{len(rows)} candidates with >=1 Pfam domain -> {OUT}", flush=True)


if __name__ == "__main__":
    main()
