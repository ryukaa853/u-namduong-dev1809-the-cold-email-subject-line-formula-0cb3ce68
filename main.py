#!/usr/bin/env python3
"""Write one cold-email subject-line formula plus a filled example."""

import os
from pathlib import Path

# Candidates considered:
# - A curiosity-gap formula ("quick idea for [trigger]"): openable, but vague.
# - A trigger + peer-proof formula: the slots force a concrete recipient
#   trigger, a named peer, a measurable result and a timeframe, and the
#   filled example follows the formula slot for slot.
# Chosen: trigger + peer proof with a low-friction playbook offer.
TEXT = (
    "Formula: [Name], saw [trigger] — [peer] [result] in [time]. "
    "Want the playbook?\n"
    "Example: Maya, saw Northwind's Austin launch — BrightMart cut "
    "stockouts 31% in 6 weeks. Want the playbook?"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
