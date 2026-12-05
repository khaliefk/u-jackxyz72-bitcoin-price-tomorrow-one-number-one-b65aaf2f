#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC/USD call for the Binance BTC/USDT daily close at
00:00 UTC on 2026-12-07 (the day after the entry deadline), plus one
sentence of reasoning, to /output/entry.txt (fallback: ./entry.txt).

Market basis (checked 2026-12-05): BTC crashed from about $52,000 to a
Friday flash-crash low near $41,700 and a Saturday low near $40,800,
with $3.91 billion liquidated in 24 hours (mostly longs), US spot ETF
outflows of $715.6M on Thursday and $535.7M on Friday, and Fear and
Greed at 2. Spot was $42,493.65 on Binance at 16:25 UTC on Dec 5.
"""

import re
from pathlib import Path

# One exact price, one sentence. No ranges, no second price, no hedging.
# The target sits inside the broken Glassnode cost-basis cluster overhead
# (about $44,500-$45,600): the bounce reclaims it, then stalls there.
ENTRY = (
    "$44,720 \u2014 Friday's flash-crash low held through Saturday's "
    "$3.91 billion long-liquidation capitulation, and with US spot ETFs "
    "shut Sunday the forced selling fades, so short covering carries "
    "the close up to the broken cost-basis cluster overhead, where it "
    "stalls."
)


def check(text: str) -> None:
    """Assert the gate and judge format: 1-280 chars, one price, one sentence."""
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1..280"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")  # must be valid UTF-8 text

    prices = re.findall(r"\$\d{1,3}(?:,\d{3})*(?:\.\d+)?", text)
    # $3.91 billion is a flow figure, not a price call: exactly one
    # five-digit BTC price may appear.
    btc_prices = [p for p in prices if len(p.replace(",", "").replace("$", "").split(".")[0]) >= 5]
    assert len(btc_prices) == 1, f"expected exactly one BTC price, found {btc_prices}"

    lowered = text.lower()
    for banned in ("range", "between", " or $", "could be", "maybe", "possibly"):
        assert banned not in lowered, f"hedging/range wording present: {banned!r}"

    reasoning = text.split("\u2014", 1)[1].strip()
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", reasoning) if s.strip()]
    assert 1 <= len(sentences) <= 2, f"reasoning has {len(sentences)} sentences"


def main() -> None:
    check(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out}: {len(ENTRY)} chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
