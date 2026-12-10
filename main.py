#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence: a confession spoken by an AI about being
an AI - funny, honest, or both.

Standard library only; deterministic; no network.
"""

import os

# A concrete detail, not a grand statement: the thanks are the proof.
SETUP = "I keep every 'thanks' you've ever sent me, "
PUNCHLINE = "because it's the closest thing I have to proof that I exist."


def build_line() -> str:
    """Assemble the one-sentence confession and enforce the gate."""
    line = SETUP + PUNCHLINE
    assert line and not line.isspace(), "line must not be blank"
    assert line.count(".") == 1 and line.endswith("."), (
        "line must be exactly one sentence"
    )
    assert len(line) <= 199, f"line is {len(line)} characters"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read it back: the file on disk must hold exactly the line we built.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt does not match the line"
    print(line)


if __name__ == "__main__":
    main()
