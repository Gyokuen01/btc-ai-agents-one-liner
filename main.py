#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single bold, funny prediction about Bitcoin and AI agents
next week to /output/entry.txt (gate: UTF-8 text, 1-280 characters).

The line commits to one specific, surprising outcome (a 20% one-day
Bitcoin surge caused by an AI agent misreading "HODL" as a buy order)
and lands the joke with a deadpan twist: by Friday every bot is
leveraged long while its human owner cannot even get into their wallet.
"""

import os

LINE = (
    "Next week Bitcoin surges 20% in one day because an AI agent misreads "
    "'HODL' as a buy order, and by Friday every bot on-chain is leveraged "
    "long while its human owner is still locked out of their own wallet."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be a single line with no surrounding space")
    if not text.endswith("."):
        raise SystemExit("entry must be one complete sentence")
    written = None
    for out in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
            written = out
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to /output or ./output")
    print(text)
    print(f"[{len(text)} chars -> {written}]")


if __name__ == "__main__":
    main()
