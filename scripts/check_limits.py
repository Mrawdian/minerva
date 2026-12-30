"""Verifies config/limits.json: every quote must exist in the source it cites.

A limit without its quote is an opinion. This script fetches each cited file at the
recorded revision and fails if a quote is not in it, word for word (markdown links,
bold, backticks and line breaks aside).

USAGE:
    python scripts/check_limits.py                  # fetch from raw.githubusercontent.com
    python scripts/check_limits.py --clones DIR     # read local clones DIR/owner__repo
    python scripts/check_limits.py --head           # is the quote still in the CURRENT file?
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIMITS_FILE = ROOT / "config" / "limits.json"


def normalize(text: str) -> str:
    """Markdown markup and whitespace removed; words and punctuation untouched."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)\s]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip()


def missing_quotes(entry: dict, read) -> list[str]:
    """Quotes of `entry` not found in their file. `read(file)` returns its text."""
    texts: dict[str, str] = {}
    missing = []
    for point in entry["points"]:
        file = point.get("file", entry["file"])
        if file not in texts:
            texts[file] = normalize(read(file))
        if normalize(point["quote"]) not in texts[file]:
            missing.append(point["quote"])
    return missing


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--clones", type=Path)
    ap.add_argument("--head", action="store_true")
    args = ap.parse_args()

    limits = json.loads(LIMITS_FILE.read_text(encoding="utf-8"))
    n_points = n_bad = 0
    for name, entry in limits.items():
        if name.startswith("_"):
            continue
        repo = entry.get("repo", name)
        rev = "HEAD" if args.head else entry["revision"]

        def read(file: str) -> str:
            if args.clones:
                return subprocess.run(
                    ["git", "-C", str(args.clones / repo.replace("/", "__")), "show", f"{rev}:{file}"],
                    check=True, capture_output=True).stdout.decode("utf-8")
            import requests
            r = requests.get(f"https://raw.githubusercontent.com/{repo}/{rev}/{file}", timeout=30)
            r.raise_for_status()
            return r.content.decode("utf-8")

        bad = missing_quotes(entry, read)
        n_points += len(entry["points"])
        n_bad += len(bad)
        print(f"{'FAIL' if bad else 'OK  '} {name}: {len(entry['points']) - len(bad)}/{len(entry['points'])}")
        for quote in bad:
            print(f"     not found: {quote}")
    print(f"{n_points - n_bad}/{n_points} quotes verified")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
