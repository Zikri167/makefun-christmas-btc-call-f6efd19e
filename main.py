from pathlib import Path

TEXT = (
    "Bitcoin fell from $59,600 on 1 Dec to $47,013 on 7 Dec, off $40,797 on 5 Dec. "
    "Flows drove it: spot ETFs lost $1.38bn in four December sessions "
    "($715.6m on 3 Dec, $535.7m on 4 Dec); exchange balances hit 2,780,245 BTC on 5 Dec, "
    "highest since Sep 2025, capping rallies below $57,000 resistance. Forced selling looks "
    "spent, though: about $7bn realized losses on 5 Dec, Deribit funding -25.8% annualized "
    "on 7 Dec, weekly RSI 25.2, and a 9 Dec hike already 97% priced. That favors 18 days "
    "of base-building over a new leg down. I assume ETF outflows ease under $200m/day "
    "after 10 Dec CPI, with no fresh quantum scare; a close below $41,000, or another "
    "$500m-plus outflow day after 10 Dec, proves this wrong. "
    "Christmas Day 2026 call: $52,000, range $48,000-$56,000, confidence 60%."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(TEXT, encoding="utf-8")
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(TEXT, encoding="utf-8")
    print(out_path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
