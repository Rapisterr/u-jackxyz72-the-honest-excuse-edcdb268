"""The Honest Excuse entry.

Writes a single honest excuse for a missed deadline (101 characters,
inside the 1-280 gate limit) to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR``
(default ``/output``), UTF-8, and nothing else. Standard library only,
deterministic: every run produces byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "The work took four hours; the other three days were me "
    "negotiating with myself over which four hours."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
