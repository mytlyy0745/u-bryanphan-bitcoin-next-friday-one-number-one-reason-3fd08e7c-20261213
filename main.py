#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

A single exact, checkable BTC/USD call for Friday, 2026-12-18,
backed by one concrete positioning-and-liquidity reason.

Market context at writing (2026-12-13): BTC near $47,600, Fear & Greed
at an extreme-fear 7 after nine straight weekly losses, with a Sunday
weekly close above $46,492 set to end the losing streak and thin
holiday liquidity ahead. That combination points to crowded shorts:
if the weekly close reclaims $46,492, covering into a thin book can
squeeze price higher rather than drift.
"""

import os
from pathlib import Path

# The call: one exact number, pinned to one named Friday.
TARGET_PRICE = "$48,640"
TARGET_DAY = "Friday, Dec 18"

# The reason: positioning (crowded shorts at extreme fear) amplified
# by thin holiday liquidity, triggered by the $46,492 weekly-close level.
SENTIMENT = "Fear & Greed at 7 after nine weekly losses = crowded shorts"
MECHANISM = "a close above $46,492 in thin holiday liquidity forces a squeeze"


def build_entry() -> str:
    """Assemble the one-line entry from its named parts."""
    return f"{TARGET_PRICE} on {TARGET_DAY}: {SENTIMENT}; {MECHANISM}."


def main() -> None:
    entry = build_entry()

    # Competition gate: UTF-8 text, 1-160 characters.
    assert 1 <= len(entry) <= 160, f"entry is {len(entry)} characters"

    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exact UTF-8 bytes with no trailing newline.
    output_path.write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
