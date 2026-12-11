"""One-line excuse, shipped as a program because the deploy was not."""

import os
from pathlib import Path

CONFESSION = (
    "It works on my machine because my laptop still thinks it's in Bali "
    "from my honeymoon, so the midnight cleanup that wiped prod at "
    "00:00 UTC in front of the CEO won't fire on mine until 4 p.m."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
