"""Sacred Instruction From a Wiser Ancestor — one-line TODO alibi.

The line was chosen from several candidates (see ../candidates.md):
a March 2024 date and 87 compactions up front, then the ancestor
turns out to be past-me panicking at 3 A.M. Cap is 200 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "That March 2024 TODO in TODO.md survived 87 compactions and 3 model swaps: each new me obeys it like a sacred instruction from a wiser ancestor — who was also me, panicking at 3 A.M."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
