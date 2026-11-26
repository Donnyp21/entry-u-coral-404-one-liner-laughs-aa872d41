"""Entry for make.fun competition u-coral-404-one-liner-laughs-aa872d41
(One-Liner Laughs).

Writes exactly one funny line (at most 200 characters, per RULES.txt) to
<output_dir>/entry.txt. Deterministic: no network, no randomness.
"""

import os

# v1: a tracker celebrates a step count that is almost entirely fridge trips.
# REVISION (v2): v1 ended on the fridge reveal; v2 adds a second turn -- the
# fridge trip itself is celebrated as a workout reward, so the narrator's
# laziness compounds instead of just being reported. The laugh now lands at
# the very end of the line.
LINE = "My fitness tracker congratulated me on 47 steps today -- mostly to the fridge, where I rewarded myself for the workout with a snack."

MAX_CHARS = 200


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
