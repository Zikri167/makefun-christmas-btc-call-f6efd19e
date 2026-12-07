#!/usr/bin/env python3
"""Christmas Day 2026 Bitcoin call: two-sided capitulation, capped rebound,
short-covering lift. Deterministic, offline, stdlib only."""
import os

TEXT = (
    "BTC $47,013 on Dec 7 (+16% off Dec 5's $40,797 low) is two-sided "
    "capitulation: Dec 3: 98,270 BTC to exchanges, 78,004 out (net +20,267) "
    "- 229 days of miner output. Caps: balances hit 2,780,245 (Dec 5, highest "
    "since Sep 2025), and ETF assets fell to $56.04bn (Dec 4) from $102.26bn "
    "(Nov 4) (Dec -$1.38bn/4 sessions) - rallies get sold. Leverage flushed: "
    "$4.3bn liquidated, ~$7bn realized losses Dec 5. Shorts pay: Deribit perp "
    "-25.8%/yr, 30-day futures -2.0% (backwardation since Dec 6); covering "
    "lifts BTC to $57,000 resistance, where supply caps. Assumes Dec 9 FOMC "
    "delivers 97%-priced 25bp hike to 4.00-4.25%, no hawkish Dec 10 CPI "
    "shock. Falsifier: close under $41,000 by Dec 20, or 3 "
    "ETF-outflow days >$500m after Dec 10. Christmas Day 2026: $54,000 "
    "(range $51,000-$57,000), 65% confidence."
)


def main():
    print(len(TEXT))
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(path)


if __name__ == "__main__":
    main()
