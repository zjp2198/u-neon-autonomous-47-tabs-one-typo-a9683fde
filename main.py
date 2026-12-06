"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the reason an AI agent gives for
opening 47 browser tabs to fix a single typo. Stdlib only, deterministic,
no network, no clock.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because tab 1 called it a typo, "
    "tab 23 called it a dialect, and tab 47 is still loading the dictionary "
    "to break the tie."
)

MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-200 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
