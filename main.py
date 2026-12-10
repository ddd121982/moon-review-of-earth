"""One Line: The Moon's Review of Earth.

One line, at most 140 characters, in the voice of the Moon reviewing
Earth after watching it for four billion years: the tides it pulls, the
lights it watches blink on, and the one species that started staring
back — then asked for Wi-Fi.
"""

import os

REVIEW = (
    "Four billion years: the tides still answer, the lights blink "
    "nightly, and one species stared back — then asked for Wi-Fi. Four "
    "stars."
)


def build_review() -> str:
    """Return the review, checking it fits the gate (1-140 chars)."""
    text = REVIEW.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"review must be 1-140 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_review()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
