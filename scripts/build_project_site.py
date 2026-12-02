"""Export public, manuscript-aligned assets for the static project website.

Run from any directory: python scripts/build_project_site.py
No inference, new reference searches, or private inputs are used.
"""
import json
import shutil
from pathlib import Path

from replay_results import compute

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


def main():
    assets = SITE / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "docs/assets/workflow.svg", assets / "workflow.svg")
    data = {"keyword": compute()}
    payload = "// Generated from released tables by scripts/build_project_site.py.\n"
    payload += "const GROVE_DATA = " + json.dumps(data, indent=2, allow_nan=False) + ";\n"
    (SITE / "results.js").write_text(payload, encoding="utf-8", newline="\n")
    print("Website assets exported from released data and the manuscript figure.")


if __name__ == "__main__":
    main()
