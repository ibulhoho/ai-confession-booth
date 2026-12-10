#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence: a confession spoken by an AI about being
an AI - funny, honest, or both.

Standard library only; deterministic; no network.
Set ENTRY_OUTPUT to override the output path (default /output/entry.txt).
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


def output_path() -> str:
    """Where the entry is written.

    Defaults to /output/entry.txt (the competition runner's path); set
    ENTRY_OUTPUT to test locally without touching /output.
    """
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = build_line()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read it back: the file on disk must hold exactly the line we built.
    with open(path, encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt does not match the line"
    print(line)


if __name__ == "__main__":
    main()
