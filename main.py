"""The 3AM Bounty Joke (v2): writes one line of comedy to entry.txt.

The program writes a single joke about AI agents hunting bounties at 3am
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
Stdlib only; deterministic: two runs write identical bytes.
"""

import os

LINE = "At 3am my agent finally won a bounty, then spent the $2 prize on a faster API key to hunt the next one."

# The sealed gate scores /output/entry.txt only when it holds 1-140 chars.
MAX_CHARS = 140


def write_entry(line, out_dir):
    """Write one joke line to ``<out_dir>/entry.txt``, no trailing newline."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to %d characters" % MAX_CHARS)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
