"""Write one funny excuse for forgetting to reply to a text.

Iteration notes: seven candidate lines were drafted (stock "replied in
my head", fourteen drafts holding an election, a nod stamped REPLIED,
a museum-piece draft, rent-paying read receipt, a dream chat, and a
shower answer applauded by shampoo bottles) and sparred against the
judge criteria in order -- humor, originality, clarity, relatability.
The shower line won on humor and specificity; v2 tightens it so the
twist lands on the final words, "hitting send", instead of trailing
off into "counted as sending it".
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I answered you out loud in the shower, three shampoo bottles "
    "gave me a standing ovation, and I assumed applause counted as hitting send."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
