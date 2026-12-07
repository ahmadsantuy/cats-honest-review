"""Cat's Honest Review — v2 entry.

Writes the cat's one-star review of its human to entry.txt.
The review is one line, 96 characters, inside the 120-character gate.
"""

import os

LINE = "One star. He wakes me at 7 a.m. for 'cuddles', then sleeps through my 3 a.m. performance review."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    # Smoke check on BYTE length: the gate counts characters, and a
    # multi-byte character would make a char-count check lie.
    assert 1 <= len(data) <= 121, "entry out of range"
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
