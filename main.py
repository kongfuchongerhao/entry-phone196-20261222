"""Your Phone at 3%: a one-line comedy entry.

The joke is not really about the battery. A dying phone is a hostage
negotiator with perfect leverage: in one pocket-sized blackout it can
strand its owner without a boarding pass, without directions, and
without the two-factor codes that unlock everything else. Listing
those three modern dependencies makes the threat instantly concrete,
and the closing instruction lands the blame exactly where it belongs
-- on the human who watched 20%, 10%, and 5% sail past and did
nothing. One sentence, first-read clear, well inside the limit.

Running this file writes that single sentence to ``entry.txt`` in the
output directory. Standard library only, no network, same bytes on
every run.
"""

import os
from pathlib import Path

LINE = (
    "I'm going down, and I'm taking your boarding pass, directions, "
    "and two-factor codes with me\u2014next time, charge me before 3%."
)
LIMIT = 140


def check_line(line: str) -> str:
    """Enforce the brief: one English sentence, at most 140 characters."""
    if len(line) > LIMIT:
        raise SystemExit(f"line is {len(line)} characters, over {LIMIT}")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("line must be exactly one sentence")
    if "3%" not in line:
        raise SystemExit("line must mention the 3% battery")
    return line


def main() -> None:
    text = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"entry.txt ready: one sentence, {len(text)}/{LIMIT} characters")


if __name__ == "__main__":
    main()
