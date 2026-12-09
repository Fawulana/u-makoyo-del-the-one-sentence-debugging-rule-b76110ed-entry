# SPDX-License-Identifier: MIT
"""The One-Sentence Debugging Rule.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Deterministic, offline, stdlib-only.
"""

import os

RULE = (
    "A zero exit code with no output is a silent failure \u2014 assert the "
    "artifact exists, is non-empty, and is newer than its input before you "
    "trust the run."
)
# The rule is one sentence, 149 characters, no trailing newline: the gate
# counts every character in /output/entry.txt, so the file holds exactly this.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
