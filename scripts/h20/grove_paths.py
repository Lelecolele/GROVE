"""Portable asset locations for the optional historical scorer entry points."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def configured_path(original):
    assets = Path(os.environ.get("GROVE_ASSET_ROOT", str(ROOT / "external")))
    outputs = Path(os.environ.get("GROVE_OUTPUT_ROOT", str(ROOT / "results")))
    exact = {
        "/path/to/tools/mmseqs/bin/mmseqs": os.environ.get("GROVE_MMSEQS", "mmseqs"),
        "/path/to/envs/grove/bin/hmmscan": os.environ.get("GROVE_HMMSCAN", "hmmscan"),
    }
    if original in exact:
        return exact[original]
    for prefix, base in (
        ("/path/to/grove", assets),
        ("/path/to/logs", outputs),
        ("/path/to/hf_cache", ROOT / ".cache" / "huggingface"),
        ("/path/to/weights", assets / "weights"),
        ("/path/to/datasets", assets / "datasets"),
        ("/tmp/grove", outputs / "tmp"),
    ):
        if original == prefix or original.startswith(prefix + "/"):
            return str(base / original[len(prefix):].lstrip("/"))
    raise ValueError("Unrecognized scorer asset location")
