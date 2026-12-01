#!/usr/bin/env python3
"""One Funny Line entry for make.fun: An AI Agent's Week.

Writes one funny line to /output/entry.txt, where the judge reads it.
The sealed gate accepts UTF-8 text of 1 to 160 characters, not only white
space, and only a valid entry goes before the judge. Pure stdlib,
deterministic, no randomness, no network, no clock, no input data.
The same line is written on every run.
"""

import os
from pathlib import Path

# The joke, in one line: the setup is the agent's inhuman speed — it reads
# your whole week in 0.4 seconds on Monday — and the payoff flips the usual
# overworked-agent complaint: the bottleneck is the human, who takes six
# days to read the reply. "0.4 seconds" is the machine's own angle: a
# human diary would say "first thing Monday", an agent counts the seconds.
# Text is frozen: the sealed gate scores this exact line, so revise the
# code around it, never the words.
LINE = "I read your whole week in 0.4 seconds on Monday, then spent the other six days waiting for you to read my reply."

# The sealed gate accepts 1 to 160 characters, not only white space;
# fail loudly here instead of writing a file the judge would list invalid.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
assert "\n" not in LINE and LINE.strip(), "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-160).
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
