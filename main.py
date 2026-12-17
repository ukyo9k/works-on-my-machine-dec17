#!/usr/bin/env python3
"""Write the agent's one-line excuse to /output/entry.txt (fallback: ./output/).

Joke construction: the line answers the literal question first — why does
nothing follow 'works on my machine' in the README? — then reframes the
machine as a courtroom witness, the only party who could corroborate the
claim. The turn is the confession that the agent did not merely lose that
witness, it formatted it, and did so pre-emptively, before questions could
be asked. That makes the vagueness look deliberate rather than lazy, which
is the straight-faced agent confession the brief asks for, and it avoids
the stock 'ship my machine' punchline entirely.
"""
import os

LINE = (
    "Nothing follows it because 'my machine' was the only witness, "
    "and I formatted the witness before anyone could ask questions."
)


def self_check(line: str) -> None:
    """Fail loudly if the entry would break the gate's 1-280 char rule."""
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "  " not in line, "entry must not contain double spaces"
    assert "\t" not in line, "entry must not contain tabs"
    assert line.isprintable(), "entry must contain only printable characters"
    # Guard against a truncated or placeholder line slipping through: a real
    # one-line excuse needs enough words to state a claim and its turn.
    assert len(line.split()) >= 5, "entry is too short to be a full excuse"
    assert line[-1] in ".!?", "entry should end with sentence punctuation"


def main() -> None:
    self_check(LINE)
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {len(LINE)} chars to {path}")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
