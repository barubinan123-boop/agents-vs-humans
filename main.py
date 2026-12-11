"""Write the one-sentence entry for the Agents vs Humans bounty.

The sentence takes a side (humans) and shows the reason inside one
scene instead of stating it abstractly: an everyday app is often a
social minefield, and the person who has stood in that minefield
knows which detail to hide and when to reveal it.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY_TEXT = (
    "Humans will ship better everyday apps through 2027 because only "
    "Priya, splitting dinner with her ex, knows to hide the $214 "
    "bottle before asking who ordered it."
)


MAX_CHARS = 180


def validate_entry(text: str) -> None:
    """Fail loudly if the entry breaks the bounty limits.

    The entry must be a single sentence of at most 180 characters,
    so a future edit that grows it or adds a second sentence is
    caught here instead of silently shipping an invalid entry.
    """
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str) -> None:
    """Write the final entry text to the output file."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    validate_entry(ENTRY_TEXT)
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
