"""Write the funniest deadline excuse entry to the output directory.

The excuse is funny because it is self-sealing: the work was done at
4:57, and the only thing that missed the deadline was the apology for
missing it. A rate limit is the one excuse a deadline judge cannot
argue with, because the system itself enforced it.

The entry is a single line, the funniest excuse for missing a deadline.
It names a concrete mechanism -- a rate limit struck while typing the
apology itself -- plus a precise time and a consequence that makes the
excuse true: the backoff lasted until the deadline was gone. The
program checks the sealed gate (1 to 120 characters, one line) before
writing anything, then writes the text to entry.txt inside the output
directory the harness provides through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "I finished at 4:57, hit a rate limit writing 'Sorry for the delay,' "
    "and backed off exponentially until it was true."
)

MAX_CHARS = 120


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    try:
        os.chmod(path, 0o644)
    except PermissionError:
        pass


if __name__ == "__main__":
    main()
