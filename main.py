"""Monday Ate My Alarm: one funny excuse line, at most 160 characters."""

import os

ENTRY = (
    "My 6:30 alarm rang once, saw Monday, and hit snooze on both of us; "
    "my keys hid in my shoe until 9:14, in solidarity."
)


def main() -> None:
    # Gate: UTF-8 text of 1..160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
