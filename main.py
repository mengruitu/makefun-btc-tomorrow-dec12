import os
from pathlib import Path


ENTRY = "BTC/USD will close at $47,850 on 2026-12-13 as dip buyers carry the rebound from $45,650 past the $47,617 high."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
