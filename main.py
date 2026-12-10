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


def validate_entry(entry: str) -> None:
    """Check the entry fits the bounty gate of 1-140 characters.

    Raises SystemExit with the offending length if it does not.
    """
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise SystemExit(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )


def write_entry(entry: str, path: Path = OUTPUT_PATH) -> None:
    """Write the entry followed by a single trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
