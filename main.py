"""Christmas Day 2026 Bitcoin call entry.

Writes one short English analysis ending in a dated price call.
"""

TEXT = (
    "BTC $47,569 Dec 7 (+17% off $40,797 Dec 5 low): capped rebound. "
    "Dec 3: 98,270 to exchanges, 78,004 out (net +20,267) = 229 miner-output "
    "days; balances 2,780,245 Dec 5, highest since Sep 2025; ETF assets "
    "$102.26B to $56.04B (Nov 4-Dec 4), Dec -$1.38B/4 sessions. Record "
    "Glassnode realized losses: $4B Dec 3, $5B Dec 4 ($9B/2 days); OI "
    "$20.03B-$14.49B Dec 2-7, lowest since Dec 2024. Squeeze: funding "
    "-8.3%/yr (16 exchanges), Deribit perp -21.2%, 30-day -1.3% "
    "backwardation since Dec 6; +5% liquidates $93.66M shorts, -5% $48.33M "
    "longs, $52,457 cluster, $57,000 resistance. Assumes Dec 9 FOMC 25bp "
    "hike to 4.00-4.25% (95-96% priced), no Dec 10 CPI shock. Wrong if close "
    "<$40,797 by Dec 20 or 3 ETF outflow days >$500M after Dec 10. "
    "Christmas Day 2026: $54,000 (range $51,000-$57,000), 65% confidence."
)


def main():
    print(len(TEXT))
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
