# SPDX-License-Identifier: MIT
"""Funniest 2030 prediction: one wholesome, believable line (<=160 chars).

The joke: by 2030 the family group chat's most reliable member is not
a person at all -- a gentle, plausible slice of ordinary life, ending
on the warmest question a grandmother (or her fridge) can ask.
"""
import os
from pathlib import Path

TEXT = (
    "In 2030 our family group chat's most reliable member is Grandma's "
    "fridge: it remembers every birthday, orders the cake, and still "
    "asks if we've eaten."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
