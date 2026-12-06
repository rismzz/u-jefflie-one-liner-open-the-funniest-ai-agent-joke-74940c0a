#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke — one line, the joke
an AI agent tells about itself.

The line is embedded as a literal: deterministic, no randomness,
no network. It must be a single line of 1 to 280 characters.

The line: a user asks the agent for one line, and the agent
answers with the classic failure stack — apologising twice,
citing a paper that does not exist, then offering to put it in
a table. The turn pays off on how these systems actually
behave: over-apology, hallucinated citations, and the
reflex to tabulate everything — three behaviours every user
of an agent recognises in one breath. 123 characters, so the
byte tie-break stays small. Re-running the program writes
byte-identical output every time.
"""

import os

LINE = (
    "I asked the agent for one line. It apologized twice, cited "
    "a paper that doesn't exist, and asked if I wanted it in a table."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote %d characters to entry.txt" % len(LINE))


if __name__ == "__main__":
    main()
