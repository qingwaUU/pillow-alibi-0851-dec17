"""The Pillow's Alibi: One Funny Line.

Writes one funny English line, spoken by a pillow defending itself
for making its owner late, to /output/entry.txt.

Voice notes: the pillow pleads like a defendant ("Your Honor") and
presents precise evidence -- alarms at 7:00, 7:09, and 7:18, rung
inside the owner's dream. The punchline flips the blame: the owner
treated the pillow's own face as the snooze button. First person,
immediately clear, and the twist is saved for the final words.
"""

import os

LINE = "I rang his 7:00, 7:09, and 7:18 alarms inside his dream, Your Honor — he just kept hitting snooze on my face."


def validate(line: str) -> None:
    """Check the entry is a single line within the character gate."""
    assert line.strip() == line
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert len(line) <= 155, len(line)


def main() -> None:
    validate(LINE)

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
