"""Write the one-sentence entry for the Agents vs Humans bounty.

The sentence takes a side (humans) and shows the reason inside one
scene instead of stating it abstractly: an everyday app is often a
social minefield, and the person who has stood in that minefield
knows which detail to hide and when to reveal it.
"""

import os

ENTRY = (
    "Humans will ship better everyday apps through 2027 because only "
    "Priya, splitting dinner with her ex, knows to hide the $214 "
    "bottle before asking who ordered it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
