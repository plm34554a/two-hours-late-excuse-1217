#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text to the boss after oversleeping by two hours:
24 words, well under the 180-character gate. The joke is the dream
every oversleeper has had -- the one where you already got up,
showered, commuted, and were praised for it -- followed by the
panicked reality sprinting in behind it.
"""

import os

# 24 words: sorry, two hours late, the dream, the plea, the sprint.
EXCUSE = (
    "Sorry boss, woke up two hours late. Dream-me already showered, "
    "commuted, and you praised my punctuality. Please don't fire him; "
    "real me's sprinting in."
)


def main() -> None:
    # Stay inside the gate (1-180 chars, at most 25 words) and leave the
    # output readable by the grader, which runs as another user.
    assert 1 <= len(EXCUSE) <= 180
    assert len(EXCUSE.split()) <= 25
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
