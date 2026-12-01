"""One Word for Monday: write the single replacement word for Monday.

The program writes one word to /output/entry.txt. The word is the whole
entry: it must read like a real name for the first day of the working
week, be easy to say and remember after hearing it once, feel brisk
rather than gloomy, and slide into ordinary sentences wherever the word
Monday would go.

The word is "Munday": a genuine English surname and a historical
spelling of Monday itself. It sounds like Monday, so "See you Munday",
"Munday morning" and "next Munday" need no explanation at all, yet it
is a name of its own rather than a description, a mood, or a joke.
"""

import os

WORD = "Munday"


def main() -> None:
    # The gate only accepts 1-20 characters of non-blank UTF-8 text with
    # no whitespace at all (a single word), so refuse to write anything
    # that would fail it instead of guessing.
    if not WORD.strip() or any(ch.isspace() for ch in WORD) \
            or not 1 <= len(WORD) <= 20:
        raise ValueError(
            f"entry word must be one word of 1-20 characters, got {WORD!r}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
