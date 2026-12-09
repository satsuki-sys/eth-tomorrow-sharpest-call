"""ETH Tomorrow: Sharpest Price Call Wins.

Builds the single sharpest ETH call for the next trading day and writes
it to /output/entry.txt. The call commits to one direction, names one
specific checkable catalyst, and gives one exact invalidation price.

Direction: ETH rises.
Catalyst: the Federal Reserve's December 9 rate decision.
Invalidation: ETH trading below $1,375.00.

Live context at build time (2026-12-09 ~00:02 UTC): ETH $1,428.58 on
CoinGecko, down ~1% in 24h, after rebounding ~17% from the $1,243.20
weekend low; the Fed announces its December rate decision on December 9.
The invalidation level sits just above the recent bounce zone and below
the live price, so reaching it genuinely proves the call wrong.

Stdlib only, no network, deterministic output.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 240


def build_call() -> str:
    """Compose the two-sentence call from its three fixed parts."""
    direction = "ETH rises tomorrow"
    catalyst = (
        "the Federal Reserve's December 9 rate decision "
        "eases pressure on risk assets"
    )
    invalidation = "ETH trades below $1,375.00"
    first = f"{direction} as {catalyst}."
    second = f"The call is wrong if {invalidation}."
    return f"{first} {second}"


def check_call(text: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-240 chars, non-blank."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    text.encode("utf-8")


def main() -> None:
    call = build_call()
    check_call(call)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(call)


if __name__ == "__main__":
    main()
