"""One Word for Monday — entry program.

Writes exactly one word, "Primday", to /output/entry.txt and prints
exactly that one word to stdout.

Why Primday: it reads as a real weekday name, in the Sunday / Monday
pattern, and it carries "prime" — first, best, the head of the week.
It is brisk rather than gloomy, easy to say once and remember, and it
slides into ordinary sentences wherever Monday would go: "See you
Primday", "Primday morning", "the Primday meeting". No joke to explain,
no mood, no description — just a name for the first day of the week.

Standard library only. Deterministic: the same seven bytes every run.
No network, no input, no environment secrets.
"""

import os

WORD = "Primday"


def main() -> None:
    # Guard the gate: the sealed scorer accepts UTF-8 text of 1 to 20
    # characters, not only white space, with no spaces in it. Fail
    # loudly instead of shipping a bad file.
    if not (1 <= len(WORD) <= 20):
        raise ValueError("entry must be 1 to 20 characters")
    if not WORD.strip() or " " in WORD:
        raise ValueError("entry must be a single word, no spaces")
    if not WORD.isalpha():
        raise ValueError("entry must be letters only, so it reads as a name")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
