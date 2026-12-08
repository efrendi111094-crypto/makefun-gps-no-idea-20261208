"""The GPS Has No Idea Where You Are.

A deterministic, standard-library-only program that writes a single
original joke line, spoken in the voice of a GPS unit to a driver who
is completely lost, to /output/entry.txt.

The joke is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.

Why this line: it keeps the GPS's own calm instruction format
("In 300 metres, please ...") and its cheerful confidence, then the
machine quietly confesses the one thing a GPS never admits -- it has
been guessing since the second roundabout, and it now outsources the
job to a human. No "recalculating" gag: the laugh comes from the
situation itself, a navigation unit giving up navigation in its own
polite register.
"""

import os

# The line: a spoken GPS instruction that ends in a confession.
# "Wind down your window and ask a human" flips the GPS's whole job
# (it exists so you never have to ask a human) and "since the second
# roundabout" pins the failure to one concrete, relatable moment.
# 1-200 characters per the gate; checked in main().
GPS_LINE = (
    "In 300 metres, please wind down your window and ask a human for "
    "directions, because I have been guessing since the second roundabout."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = GPS_LINE
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "the entry is a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
