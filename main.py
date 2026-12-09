"""Out-of-Office One-Liner Showdown entry.

Writes a single short out-of-office auto-reply line to
``<OUTPUT_DIR>/entry.txt`` (``/output/entry.txt`` by default).

Pure Python standard library; no network, no secrets, no dependencies.
The line is written exactly as-is: one line, no trailing newline, so the
gate sees exactly the characters of the message itself.
"""

import os
from pathlib import Path

LINE = (
    "Out of office, chasing sunshine and pretending my inbox doesn't "
    "exist \u2014 back Monday, glad to hear from you."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
