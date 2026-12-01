"""Pitch a Game in One Line — SPEEDGHOST.

Writes the one-line pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The competition allows at most 140 characters
in a single line; the pitch below is 129.

Stdlib only. No network, no clock, no randomness: two runs produce
byte-identical output.
"""

import os

PITCH = (
    "SPEEDGHOST: haunt your own world-record run as the ghost of the "
    "speedrunner who died on the final jump — finish it, or stay dead."
)

MAX_CHARS = 140


def main() -> None:
    line = PITCH.strip()
    assert line, "pitch must not be empty"
    assert "\n" not in line, "pitch must be exactly one line"
    # The line must do a whole pitch's work: name the game (SPEEDGHOST),
    # show the hook (you haunt your own record run), and end on a stake
    # (finish it, or stay dead) — no word is filler.
    assert "  " not in line, "pitch must not contain double spaces"
    assert len(line) <= MAX_CHARS, (
        f"pitch is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    assert back == line + "\n", "read-back mismatch"
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
