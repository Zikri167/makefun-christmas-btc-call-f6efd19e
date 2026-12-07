"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin analysis ending with a concrete
Christmas Day 2026 price call to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec, up 16% from Saturday's "
    "$40,797 low, 21% under its 1 Dec close of $59,600. The "
    "crash was flow-driven, not a protocol failure: US spot ETFs lost "
    "$6.2bn in November and $536m on 4 Dec (Farside), and 98,270 BTC "
    "hit exchanges on 3 Dec, the most since Nov 2022; balances are "
    "2.78m BTC. Leverage is flushed: $4.3bn was liquidated, Deribit "
    "perpetual funding is -26% annualised, futures sit in "
    "backwardation, and shorts pay to hold risk. Miners add ~450 "
    "BTC a day post-halving, and the 9 Dec Fed hike is 97% priced. I "
    "assume outflows slow below $200m a day and no cryptographic flaw "
    "is found. The call fails if outflows stay above $500m a day or "
    "the Fed signals more 2027 hikes, retesting $41,000. "
    "Christmas Day 2026 call: $53,500, range $47,000-$59,000, 60% "
    "confidence."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
