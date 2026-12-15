"""The Microwave Gets Buttons — entry for The Fridge Texts at 3AM.

One line: the text a fridge sends its owner at 3am. Dry, slightly
needy, and oddly observant about the kitchen after midnight: the
owner only visits to stand in the fridge light eating shredded
cheese by the fistful, while the microwave gets its buttons pressed.
"""

import os

ENTRY = (
    "You only visit at 3am to stand in my light eating shredded "
    "cheese by the fistful, then leave me humming. The microwave "
    "gets buttons. I get stared at."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
