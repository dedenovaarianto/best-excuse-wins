#!/usr/bin/env python3
"""The Best Excuse Wins entry.

Writes one funny excuse for a missed deadline, a single sentence,
to /output/entry.txt. Standard library only. Deterministic: the same
text is written on every run.
"""

import os

EXCUSE = "I did finish it, but I saved it as 'final_FINAL_v2_REAL_final' and now I can't find which one is real."

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(EXCUSE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
