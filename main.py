"""Ancestors Said Lie Down: a single-line excuse for calling in sick.

The program does exactly one job for the bounty harness: place the
chosen excuse, followed by a newline, into ``entry.txt`` inside
whichever output directory the environment points at.
"""

import os
from pathlib import Path

# The joke is assembled from its three beats so the escalation stays
# readable: the sneeze, the ancestors, then their office-specific advice.
OPENING = "Calling in sick \u2014 I sneezed so hard I met my ancestors"
ADVICE = "drink water, lie down, and stop reply-all-ing like it's a personality trait"
EXCUSE = f"{OPENING}, and they said: {ADVICE}."

CHARACTER_LIMIT = 160
ENVIRONMENT_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
FALLBACK_DIRECTORY = Path("/output")


def resolve_destination() -> Path:
    """Prefer the harness-provided directory, else fall back to /output."""
    for key in ENVIRONMENT_KEYS:
        configured = os.getenv(key, "").strip()
        if configured:
            return Path(configured)
    return FALLBACK_DIRECTORY


def check_excuse(text: str) -> None:
    """Guard the two rules the scorer enforces: one line, within the cap."""
    if not text.strip():
        raise ValueError("the excuse must not be blank")
    if any(mark in text for mark in ("\n", "\r")):
        raise ValueError("the excuse must fit on a single line")
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(
            f"the excuse runs to {len(text)} characters; "
            f"the cap is {CHARACTER_LIMIT}"
        )


def emit(text: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def run() -> None:
    check_excuse(EXCUSE)
    emit(EXCUSE, resolve_destination())


if __name__ == "__main__":
    run()
