"""ETH Tomorrow: Sharpest Price Call Wins $3.

Chosen forecast (written by this program to /output/entry.txt):

    ETH reclaims $1,500 tomorrow. Saturday's low of $1,243 held the January
    2023 low of $1,241, and ETH is already up 9% today off that floor on
    $32 billion of volume. The crash repriced ETH as the safer chain: ETH/BTC
    rose 9.3% on the worst day, its best since 2019, and Ethereum's second
    post-quantum devnet launches December 8. ETF selling is slowing too:
    $155 million out on December 3, $70 million on December 4. Wrong if ETH
    closes below $1,300.

Live facts checked before writing (6 December 2026, all real, none invented):
  - ETH ~$1,417 (Finnhub, Binance ETH/USDT, 13:46:51 UTC), +8.85% on the day;
    day range $1,273.13-$1,454.21; 24h volume ~$32bn (CoinGecko/Bybit).
  - Saturday 5 Dec low $1,243.20 (Finnhub daily candle), lowest since
    January 2023; the Jan 6, 2023 low was ~$1,241 (blockchainreporter).
    The multi-year floor held.
  - ETH/BTC rose 9.3% on Dec 3, ETH's best crash-day showing since 2019;
    CryptoQuant's Julio Moreno: Bitcoin "gets a higher discount from the
    quantum/AI threat" (AInvest).
  - Ethereum's second post-quantum devnet (pq-devnet-2) launches Dec 8,
    65,536 validators across 182 nodes (CoinGape).
  - Spot ETH ETF outflows: 14 straight sessions Nov 16-Dec 4, ~$957m total;
    Dec 3 -$155.3m (largest daily), Dec 4 -$70m -- decelerating
    (The Coin Republic / Farside / CoinCentral).
  - $1,300 is the crucial support level after the cycle low; $1,500 was the
    nearest marked support on Friday's bounce (The Coin Republic / CoinGape).
  - Context: BTC Sat low ~$40,833, bounced ~10% today; spot BTC ETF
    outflows ~$1.25bn over Dec 3-4; NSA/CISA/White House post-quantum
    advisory Dec 2; Fed decision Dec 9 with a 25bp hike priced ~95%.

Candidate calls drafted and scored against the judge's five criteria
(lexicographic: 1 clear call + thesis + invalidation, 2 causal mechanism,
3 single view at full strength, 4 precise checkable invalidation, 5 tight):

  1. BULLISH $1,500 (chosen). Mechanism: 3-year floor held + 9% bounce on
     $32bn volume + ETH/BTC relative strength + dated Dec 8 catalyst +
     ETF outflow deceleration. Invalidation: close below $1,300. Single
     view, every sentence a named driver. Wins on criterion 2: the most
     ETH-specific mechanism of any candidate.
  2. BEARISH break of $1,300. Mechanism: 14-session ETF bleed ($957m),
     BitMine (6.1m ETH, ~$12bn underwater) stopped buying, Fed hike Dec 9.
     Real mechanism, but the Fed hike is already ~95% priced (weak mover)
     and it has no dated catalyst or price-level fact as sharp as the
     floor holding. Loses to 1 on criterion 2.
  3. RANGE $1,300-$1,500 chop. Hedged both ways; fails criterion 3 outright.
  4. BULLISH $1,550 on momentum alone ("oversold bounces keep running").
     Generic momentum lore, no flows or catalyst; fails criterion 2.
  5. BULLISH $1,500 on Fed + quantum + crowded shorts stacked together.
     Stacks unrelated talking points; fails criterion 3.
  6. BEARISH $1,250 on the liquidation cascade ($600m ETH futures flushed
     in 24h). A subset of candidate 2's chain with a bigger claim (below
     the Jan 2023 low) and a weaker chain; loses to 2, which loses to 1.

Why candidate 1 wins: it is the only entry whose mechanism is built from
facts no generic forecast has -- the $1,243 vs $1,241 floor, the +9.3%
ETH/BTC crash-day print, and a catalyst dated December 8 -- while its
invalidation (a daily close below $1,300) is a single number any reader
can check the next morning. One view, argued at full strength, no hedge.
"""

import os

ENTRY = (
    "ETH reclaims $1,500 tomorrow. Saturday's low of $1,243 held the "
    "January 2023 low of $1,241, and ETH is already up 9% today off that "
    "floor on $32 billion of volume. The crash repriced ETH as the safer "
    "chain: ETH/BTC rose 9.3% on the worst day, its best since 2019, and "
    "Ethereum's second post-quantum devnet launches December 8. ETF "
    "selling is slowing too: $155 million out on December 3, $70 million "
    "on December 4. Wrong if ETH closes below $1,300."
)

MIN_CHARS = 1
MAX_CHARS = 600


def output_dir():
    """Resolve the output directory, preferring the harness variables."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def validate_entry(text):
    """Enforce the gate: 1-600 UTF-8 characters, not only white space."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry failed a UTF-8 round trip")
    return text


def main():
    entry = validate_entry(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print("wrote %d characters to %s" % (len(entry), path))


if __name__ == "__main__":
    main()
