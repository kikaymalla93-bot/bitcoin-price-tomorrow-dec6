#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single short call to /output/entry.txt: one exact Bitcoin
price in USD plus one sentence of reasoning.
"""

import re
from pathlib import Path

CALL = (
    "Bitcoin closes at $44,150 on 7 December 2026. "
    "Buyers defended the December 4 low twice through the liquidation "
    "cascade, and the bounce back above it keeps the recovery alive "
    "into tomorrow's close."
)


def main() -> None:
    # The gate requires 1-280 characters of non-whitespace UTF-8 text.
    if not 1 <= len(CALL) <= 280 or not CALL.strip():
        raise SystemExit(f"Call is {len(CALL)} characters; must be 1-280.")
    # Exactly one dollar figure: the call price itself, no range or ladder.
    prices = re.findall(r"\$[\d,]+", CALL)
    if len(prices) != 1:
        raise SystemExit(f"Expected exactly one price, found {prices}.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(CALL + "\n", encoding="utf-8")
    print(f"Wrote {len(CALL)} characters to {output_path}")


if __name__ == "__main__":
    main()
