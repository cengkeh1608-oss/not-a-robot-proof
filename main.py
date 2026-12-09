"""Entry for Funniest "I'm Not a Robot" Proof Wins.

Writes one single-sentence proof of humanity (17 words) to
/output/entry.txt. The proof works by evidence, not assertion:
repeated failure at a trivial machine task, plus blame aimed at
furniture, alone.
"""

import os

ENTRY = (
    "I typed my own password wrong four times today, "
    "then blamed the keyboard out loud, twice, alone."
)


def check(entry):
    words = entry.split()
    assert 1 <= len(words) <= 25, "entry must be at most 25 words"
    assert entry.endswith("."), "entry must be one sentence"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(entry.encode("utf-8")) <= 250, "gate: 1-250 bytes"


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    check(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
