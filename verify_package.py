"""Check release hashes and replay retained evidence in a temporary copy."""
from __future__ import annotations
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent


def verify_manifest(root=ROOT):
    paths = []
    for line in (root / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        path = PurePosixPath(relative)
        if path.is_absolute() or ".." in path.parts or "\\" in relative or ":" in relative:
            raise ValueError("Unsafe manifest path")
        target = root / relative
        if not target.resolve().is_relative_to(root.resolve()):
            raise ValueError("Manifest path escapes repository")
        if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch: {relative}")
        paths.append(relative)
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("Empty manifest or duplicate paths")
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures", action="store_true", help="Also rebuild supplementary figures (requires LaTeX)")
    args = parser.parse_args()
    paths = verify_manifest()
    print(f"[PASS] SHA-256: {len(paths)} payload files", flush=True)
    checks = [
        ("280 manuscript checks", ["src/grove_final_manuscript_claim_gate.py"]),
        ("11 traceability checks", ["src/grove_reviewer_audit.py"]),
        ("451-row structural scatter", ["paper/figures/build_fig3_data.py"]),
        ("keyword reference-control aggregation", ["src/grove_w2_leaderboard_5sys.py"]),
        ("210-pair ESM3 bootstrap", ["src/grove_esm3_conditioned_matched_audit.py"]),
        ("candidate-level keyword table", ["scripts/replay_results.py"]),
        ("regression and input-validation tests", ["-m", "unittest", "discover", "-s", "tests", "-v"]),
    ]
    if args.figures:
        checks.append(("four supplementary figures", ["paper/figures/gen_fig_supplement.py"]))
    with tempfile.TemporaryDirectory(prefix="grove-replay-") as temporary:
        sandbox = Path(temporary)
        for relative in paths:
            dest = sandbox / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, dest)
        (sandbox / "to_human").mkdir(exist_ok=True)
        for label, command in checks:
            completed = subprocess.run([sys.executable, *command], cwd=sandbox,
                                       capture_output=True, text=True, encoding="utf-8", errors="replace")
            if completed.returncode:
                print(completed.stdout)
                print(completed.stderr, file=sys.stderr)
                raise RuntimeError(f"Replay failed: {label}")
            print(f"[PASS] {label}", flush=True)
        for name in ("grove_w2_leaderboard_5sys.json", "grove_esm3_conditioned_matched_audit.json"):
            relative = Path("data/processed") / name
            if json.loads((ROOT / relative).read_text()) != json.loads((sandbox / relative).read_text()):
                raise RuntimeError(f"Recomputed result differs from released artifact: {name}")
        print("[PASS] regenerated leaderboard and matched-pair JSON equal released results", flush=True)
    verify_manifest()
    print("[PASS] tracked inputs unchanged; no model inference was run", flush=True)


if __name__ == "__main__":
    main()
