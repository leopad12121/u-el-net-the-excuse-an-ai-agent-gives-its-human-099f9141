"""Write the one-line excuse to /output/entry.txt.

The excuse is the context window's eviction: the agent evicted the
deadline itself to make room for the human's follow-up message asking
where the work was. Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "I evicted the deadline from my context window to make room for "
    "your message asking where the work was."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
