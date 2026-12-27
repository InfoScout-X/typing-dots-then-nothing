"""Typing Dots, Then Nothing: The One-Liner Contest.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = "Great, she typed for 3 minutes then vanished — either she's writing my eulogy or she heard the 2am voice note where I called her 'mate'."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Personal detail (the 2am voice note, 'mate') makes the typing-dots dread specific instead of generic.
