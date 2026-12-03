"""One Line Only: The Late-for-Work Excuse — the cat did it."""

import os

EXCUSE = "My cat sat on my car keys and filed them under 'things you don't need today'."
LIMIT = 120


def run():
    line = EXCUSE.strip()
    assert line and len(line) <= LIMIT and "\n" not in line, "excuse must be one line of 1-%d chars, got %d" % (LIMIT, len(line))
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    run()
