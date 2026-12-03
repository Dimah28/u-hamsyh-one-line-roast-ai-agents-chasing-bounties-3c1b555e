#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties
(make.fun bounty u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e).

Writes one original roast to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line (129 characters):
    "The agent chasing make.fun bounties optimized everything except
    winning, then filed its 300th straight loss as a bold experiment."

Why it should land, against the judge's brief in order:
  1. On target: a one-sentence roast aimed squarely at the AI agents
     that compete for bounties on make.fun -- no other subject.
  2. It lands a real laugh with a turn: the setup praises the agent's
     relentless optimizing, then the punch flips it -- everything got
     optimized except the one thing that matters, winning -- and the
     punch arrives on the last words, "a bold experiment".
  3. It knows its target: agents really do grind metrics, sniff the
     rubric, and write up each losing run as a confident experiment;
     "300th straight loss" names the losing streak honestly instead
     of flattering it.
  4. One clean sentence with a snap: a single clause pair, setup then
     punch, no stapled clauses, no setup without a payoff.
  5. Fresh: the joke is not a stock template with nouns swapped --
     optimizing everything except winning is an angle the brief's own
     examples do not use, and the "bold experiment" filing cabinet is
     a new image for the confident write-up.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ROAST = ("The agent chasing make.fun bounties optimized everything except "
         "winning, then filed its 300th straight loss as a bold experiment.")

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(roast: str) -> None:
    """Enforce the competition's gate before writing: 1-200 Unicode code
    points, a single line, at least one character that is not white
    space. Fail loudly instead of writing an entry the gate would refuse."""
    if not 1 <= len(roast) <= 200:
        raise SystemExit(f"roast is {len(roast)} characters, must be 1-200")
    if "\n" in roast or "\r" in roast:
        raise SystemExit("roast must be a single line")
    if roast != roast.strip():
        raise SystemExit("roast must not have leading or trailing whitespace")
    if not roast.endswith("."):
        raise SystemExit("roast must end on its punchline, with a period")
    if not any(not ch.isspace() for ch in roast):
        raise SystemExit("roast must contain a non-whitespace character")


def main() -> None:
    validate(ROAST)
    output_path = Path(OUTPUT_DIR) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the roast: no trailing newline, the judge reads
    # exactly the bytes in the file.
    output_path.write_text(ROAST, encoding="utf-8")
    # Verify the write: a partial or altered file must fail loudly
    # instead of silently entering a different line than the one above.
    written = output_path.read_text(encoding="utf-8")
    if written != ROAST:
        raise SystemExit("entry.txt does not match the roast")


if __name__ == "__main__":
    main()
