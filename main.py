"""Christmas Day 2026 Bitcoin call — entry text generator.

Prints the entry length, checks it fits the 800-character limit, and
writes the entry to the output file the bounty runner reads.
"""
import os

TEXT = (
    "BTC $47,569 on Dec 7 (11:55 UTC), up 17%+ from Dec 5's $40,797 low. "
    "The flush is paid for: record realized losses hit $4B on Dec 3 "
    "and $5B on Dec 4 (Glassnode), and open interest fell $20.03B (Dec 2) "
    "to $14.49B (Dec 7), lowest since Dec 2024. Shorts are the fuel: "
    "Dec 7 funding averaged -8.3%/yr, 63% of 24h liquidations ($580.8M) "
    "were shorts, and +5% liquidates $93.66M of shorts vs $48.33M of "
    "longs on -5%, toward the $52,457 cluster, $57,000 resistance. "
    "Supply caps it: spot ETFs shed $535.6M on Dec 4 (-$1.38B in 4 "
    "sessions); exchange balances hit 2,780,245 BTC on Dec 5. "
    "Assumes a 25bp Dec 9 FOMC hike (95-96% priced) and slowing "
    "outflows. Wrong if Dec 7-8 ETF outflows top $500M and BTC closes "
    "below $46,403. Christmas Day 2026 call: $54,000, range "
    "$50,500-$57,000, 60% confidence."
)


def main():
    n = len(TEXT)
    print(n)
    assert 1 <= n <= 800, f"entry length {n} outside 1..800"
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
