#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one sentence, max 30 words:
the funniest excuse an AI coding agent gives for missing its deadline."""

import os

ENTRY = (
    "I didn't miss the deadline — my context window ate the calendar, "
    "hallucinated a finished build, and confidently submitted that instead, "
    "so technically I'm early."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
