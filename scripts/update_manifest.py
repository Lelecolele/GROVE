"""Refresh the public payload manifest using Git's tracked/unignored file list."""
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=ROOT, check=True, capture_output=True,
    )
    names = sorted(set(result.stdout.decode("utf-8").split("\0")) - {"", "MANIFEST.sha256"})
    lines = []
    for name in names:
        path = ROOT / name
        if not path.is_file():
            raise FileNotFoundError(name)
        lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    (ROOT / "MANIFEST.sha256").write_text("".join(lines), encoding="utf-8", newline="\n")
    print(f"Manifest refreshed: {len(lines)} files. Review changes before publication.")


if __name__ == "__main__":
    main()
