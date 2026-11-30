#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single roast line about AI assistants to /output/entry.txt.
Pure standard library, fully deterministic: the same line every run.
"""

import os

# The roast: one line, aimed at AI assistants, with a surprise snap —
# the assistant does the thinking, the human is reduced to a signature.
# Why this line: it names something specific and recognisable (the AI
# assistant finishing your words), the twist lands on "excuses" then
# "signature", and it stays short so the laugh arrives in one breath.
ROAST = "My AI assistant now finishes my sentences, my emails, and my excuses \u2014 I'm just the signature."


def main() -> None:
    text = ROAST.strip()
    assert text, "roast must not be empty"
    assert "\n" not in text, "roast must be a single line"
    assert 1 <= len(text) <= 160, "gate: entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
