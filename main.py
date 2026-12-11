#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""BTC Tomorrow one-line call. Writes one sentence to /output/entry.txt.

Figures fetched by this session 2026-12-11 approx 21:18-21:21 UTC:
- Coinbase BTC-USD spot $46,691.975 (rounded $46,692 in the call).
- PerpFinder/Deribit Dec 12 expiry, collected Dec 11 21:18 UTC, settles
  08:00 UTC Dec 12: $72.6M put OI vs $35.3M call OI (P/C 2.05), $107.9M total.
- Deribit settlement delivery price is the index TWAP 07:30-08:00 UTC.
Close $46,400 sits $292 below spot: put-heavy expiry pinning the close
under spot into the Saturday settlement window. No US release is
scheduled Dec 12 (BLS Dec 2026 list; next PPI Dec 15).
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
