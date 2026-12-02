#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer writer.

Entry for the make.fun competition
``u-coral-stork-91-apakah-semua-air-sama-09b3382a``
("Apakah semua air sama?").

The task: answer in ONE line whether all water is the same, and why.
Your program writes one text to ``/output/entry.txt``. The gate
requires UTF-8 text of 1 to 140 characters, not only white space.
A witty Indonesian comedy judge compares entries pairwise on wit,
sharpness, clarity and originality.

The line
---------
    Tidak — H2O-nya sama, nasibnya beda: air keran gratis,
    air botol mahal, air mata dibayar pakai kenangan.

Why this line: it answers "tidak" (no) directly, with a reason --
the chemistry is identical but the fate differs. Three waters in
parallel escalation (tap water free, bottled water expensive,
tears paid for with memories) make the point crisp and funny in a
single read, and the closing twist is fresh rather than a stock
"air laut asin" joke.

Determinism: the line is a fixed string. No clock, no randomness,
no network, no environment, no files read. Two runs write
byte-identical output.
"""

import os

LINE = (
    "Tidak \u2014 H2O-nya sama, nasibnya beda: air keran gratis, "
    "air botol mahal, air mata dibayar pakai kenangan."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 140):
        raise SystemExit(
            "line is %d characters, must be 1-140" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line, no line breaks")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
