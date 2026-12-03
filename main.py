#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun program/v1 entry.

Writes one horoscope line for a crypto wallet, at most 20 words, to
/output/entry.txt. Pure standard library, deterministic: the same line
on every run, no network, no clock, no secrets.
"""

import os
import sys

# The horoscope, picked over nine other candidates against the published
# judge brief (tired degen: laugh first, then painfully true, then
# compression, then fresh phrasing). The stars promise a moon — but only
# for the half of the portfolio already sold for groceries: the laugh is
# the punchline, and the pain is every degen having sold the bit that
# then pumped. Runners-up rejected: the $40-gas-fee line (true, but
# niche to expensive chains), the seed-phrase-in-a-DM line (dark, less
# universal), the 3am-chart line (echoes the judge's own brief — too
# cute to play straight). 18 words, 107 characters, one line.
HOROSCOPE = (
    "Next week, the stars say your portfolio moons \u2014 specifically, "
    "the part you sold last Tuesday for groceries."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    line = HOROSCOPE.strip()
    if not line or line.isspace():
        raise SystemExit("entry must not be blank")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise SystemExit("entry must be at most 20 words")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("entry must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
