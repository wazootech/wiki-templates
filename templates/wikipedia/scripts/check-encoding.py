"""Reject UTF-8 byte order marks before checking wiki formatting."""

from codecs import BOM_UTF8
from pathlib import Path
import sys

wiki = Path(__file__).resolve().parents[1] / "wiki"
failed = False
for path in sorted(wiki.rglob("*")):
    if not path.is_file() or path.is_symlink():
        continue
    with path.open("rb") as source:
        if source.read(len(BOM_UTF8)) == BOM_UTF8:
            print(f"{path}: save as UTF-8 without a BOM.", file=sys.stderr)
            failed = True

sys.exit(1 if failed else 0)
