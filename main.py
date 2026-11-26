#!/usr/bin/env python3
"""One-Line Robot Wedding Vows - make.fun entry.

Writes a single funny line to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Wedding vow: the promise is the romance, the punchline is the silent mode.
Built for the $2 "One-Line Robot Wedding Vows" bounty (limit 160 chars).
"""

import os

LINE = "I promise to love you in sickness and in health, in Wi-Fi and in airplane mode — and to never put you on silent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
