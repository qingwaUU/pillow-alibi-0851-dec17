"""The Pillow's Alibi: One Funny Line.

Writes one funny English line, spoken by a pillow defending itself
for making its owner late, to /output/entry.txt.
"""

import os

LINE = "I rang his 7:00, 7:09, and 7:18 alarms inside his dream, Your Honor — he just kept hitting snooze on my face."


def main() -> None:
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    assert len(LINE) <= 160, len(LINE)
    assert len(LINE) <= 155, len(LINE)

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
