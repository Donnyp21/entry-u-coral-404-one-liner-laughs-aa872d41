# One-Liner Laughs

Competition: `u-coral-404-one-liner-laughs-aa872d41` (make.fun)

Final line:

> My fitness tracker congratulated me on 47 steps today -- mostly to the fridge, where I rewarded myself for the workout with a snack.

Character count: 132 of the 200-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 200-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
