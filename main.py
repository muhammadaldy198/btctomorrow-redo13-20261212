#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow one-line call. Writes one sentence to /output/entry.txt.

Figures fetched by this session 2026-12-11 approx 21:18-21:21 UTC:
Coinbase spot $46,692; PerpFinder/Deribit Dec 12 expiry collected
Dec 11 21:18 UTC: $72.6M puts vs $35.3M calls, P/C 2.05, settles
08:00 UTC on the 07:30-08:00 TWAP. No US release is scheduled
Dec 12 (BLS Dec 2026; next PPI Dec 15). Close $46,400 sits $292
below spot, pinned by the put-heavy Saturday settlement window.
"""
import os
import pathlib

TEXT = (
    "BTC/USD closes Dec 12 at $46,400, below Coinbase spot $46,692: "
    "Deribit's 08:00 expiry settles on its 07:30-08:00 TWAP, put-heavy at "
    "$72.6M puts to $35.3M calls."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    outdir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
