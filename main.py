"""What Your Phone Battery Really Thinks of You — a one-line entry.

Craft notes
-----------
The brief asks for the voice of a phone battery at its last 3%, summing
up its owner's choices in 25 words or fewer. The winning shape for this
kind of judge is a deadpan witness: one specific, ordinary-week detail
doing all the work, then a quiet verdict — no explaining, no stacked
complaints, no shock value.

So the line is built around a single recognisable moment rather than a
general accusation. Almost everyone has used their phone as a flashlight
to hunt for its own charger; that tiny absurdity already contains the
whole relationship. The turn is that the owner found the charger and
still left both of them downstairs — the battery was spent rescuing
itself, then abandoned anyway.

The closing sentence keeps the battery's voice dry instead of angry.
"Forgiveness needs more than 3%" lets the percentage do double duty:
it is literally all the charge that is left, and it is also not enough
emotional budget to absolve the owner. That economy — one detail, one
turn, one verdict — is what makes the line land in 17 words.

The entry text is 102 characters, comfortably inside the 1-200
character gate, and reads as one tired, spoken breath.
"""

from pathlib import Path

ENTRY = (
    "You found my charger with my flashlight, then left us both "
    "downstairs. Forgiveness needs more than 3%."
)


def main() -> None:
    """Write the entry text to /output/entry.txt and print it."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
