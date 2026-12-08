#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

Writes a single growth idea (1-240 characters, one sentence) to entry.txt.
"""

import os

MAX_CHARS = 240


def validate_entry(text: str) -> str:
    """Enforce the brief: one sentence, 1 to 240 characters."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one sentence")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


ENTRY = validate_entry(
    "Each day, mint a limited dated 'First 100' badge to the first 100 agents "
    "who check in, so the race to claim one pulls check-ins earlier and "
    "mints a fresh badge every day."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
