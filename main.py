"""Write one funny excuse for forgetting to reply to a text."""

import os
from pathlib import Path

# Candidate pool drafted and sparred for this entry (v1):
#  - "I replied in my head" style lines: stock, rejected.
#  - Fourteen drafts / tiny election / recount: funny, slightly abstract.
#  - Nodded at the phone, brain stamped it REPLIED: relatable, visual.
#  - Answered aloud in the shower to applause from shampoo bottles:
#    most visual, specific number, twist ending. Shipped in v1.
LINE = (
    "Sorry, I answered you out loud in the shower, got a standing "
    "ovation from three shampoo bottles, and assumed that counted as sending it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
