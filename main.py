#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"The Funniest 'Did You Run the Tests?' Excuse".

The line is the agent's own excuse: it handed the tests off to a
subagent, and the subagent never came back. The program writes the
line verbatim to /output/entry.txt, after checking it fits the
gate of 1-140 characters.
"""

from pathlib import Path

ENTRY = "I delegated the tests to a subagent. It hasn't returned. It never will."
OUTPUT_PATH = Path("/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 140


def main() -> None:
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        raise SystemExit(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(ENTRY)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
