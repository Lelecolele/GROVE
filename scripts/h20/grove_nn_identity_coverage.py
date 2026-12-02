#!/usr/bin/env python
"""MMseqs2 nearest-reference identity plus coverage for a GROVE manifest."""
from __future__ import annotations

from grove_paths import configured_path
import csv
import os
import subprocess
from pathlib import Path

MMSEQS = os.environ.get("MMSEQS", configured_path("/path/to/tools/mmseqs/bin/mmseqs"))
IN = Path(os.environ.get("GROVE_IN", configured_path("/path/to/grove/grove_adversarial_retrieval_manifest.csv")))
REFS = Path(os.environ.get("GROVE_REFS", configured_path("/path/to/grove/grove_w1_refs.fasta")))
OUT = Path(os.environ.get("GROVE_OUT", configured_path("/path/to/logs/grove_adversarial_retrieval_nn_coverage.csv")))
TMP = Path(os.environ.get("GROVE_TMP", configured_path("/tmp/grove")))


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    rows = read_rows(IN)
    tag = OUT.stem
    query_fasta = TMP / f"{tag}.fasta"
    result_m8 = TMP / f"{tag}.m8"
    tmp_dir = TMP / f"{tag}_tmp"
    TMP.mkdir(parents=True, exist_ok=True)
    with query_fasta.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(f">{row['cand_id']}\n{row['seq']}\n")
    fmt = "query,target,fident,alnlen,qstart,qend,tstart,tend,qlen,tlen,qcov,tcov,evalue,bits"
    cmd = [
        MMSEQS,
        "easy-search",
        str(query_fasta),
        str(REFS),
        str(result_m8),
        str(tmp_dir),
        "--format-output",
        fmt,
        "-s",
        "7.5",
        "--max-seqs",
        "10",
        "-e",
        "10",
        "-v",
        "1",
    ]
    print("[nn_coverage] " + " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)

    best_identity: dict[str, dict[str, object]] = {}
    best_risk: dict[str, dict[str, object]] = {}
    with result_m8.open(encoding="utf-8") as handle:
        for line in handle:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 14:
                continue
            q, t = parts[0], parts[1]
            identity = float(parts[2])
            qcov = float(parts[10])
            tcov = float(parts[11])
            risk = identity * min(qcov, tcov)
            rec = {
                "nearest_ref": t,
                "identity": identity,
                "qcov": qcov,
                "tcov": tcov,
                "coverage_risk": risk,
                "alnlen": parts[3],
                "evalue": parts[12],
                "bits": parts[13],
            }
            if q not in best_identity or identity > float(best_identity[q]["identity"]):
                best_identity[q] = rec
            if q not in best_risk or risk > float(best_risk[q]["coverage_risk"]):
                best_risk[q] = rec

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "cand_id",
            "nearest_ref_identity_hit",
            "nearest_ref_identity",
            "identity_qcov",
            "identity_tcov",
            "identity_coverage_risk",
            "nearest_ref_risk_hit",
            "max_coverage_risk",
            "risk_hit_identity",
            "risk_hit_qcov",
            "risk_hit_tcov",
        ])
        for row in rows:
            ident = best_identity.get(row["cand_id"])
            risk = best_risk.get(row["cand_id"])
            writer.writerow([
                row["cand_id"],
                ident["nearest_ref"] if ident else "",
                round(float(ident["identity"]), 6) if ident else 0.0,
                round(float(ident["qcov"]), 6) if ident else 0.0,
                round(float(ident["tcov"]), 6) if ident else 0.0,
                round(float(ident["coverage_risk"]), 6) if ident else 0.0,
                risk["nearest_ref"] if risk else "",
                round(float(risk["coverage_risk"]), 6) if risk else 0.0,
                round(float(risk["identity"]), 6) if risk else 0.0,
                round(float(risk["qcov"]), 6) if risk else 0.0,
                round(float(risk["tcov"]), 6) if risk else 0.0,
            ])
    print(f"[nn_coverage] hits={len(best_identity)}/{len(rows)} wrote {OUT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
