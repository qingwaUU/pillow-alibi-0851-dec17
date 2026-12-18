"""Clocked Out at Seven — The Pillow's Alibi: One Funny Line.

Voice notes:
- The pillow pleads its case in the first person, opening with a
  courtroom "Your Honor" so the alibi framing lands immediately.
- Its logic is a night-shift worker's, not a hostage's or a snooze
  button's: it clocked out at seven, and eight hours under a
  snoring head is a full shift already worked.
- The concrete numbers (seven, eight hours, a full shift) carry
  the evidence; the blame flip is saved for the final words —
  mornings were never part of the job.
- One crisp line, one joke, no saturated lane words: no snooze,
  alarm, drool, hostage, cool side, witness, or memory foam.
- At 124 characters the line stays comfortably inside the
  160-character limit, so nothing is padded and the punchline —
  "doesn't do mornings" — is literally the last thing read.
"""

import os

LINE = (
    "Your Honor, I clocked out at seven: eight hours under his "
    "snoring head is a full shift, and this pillow doesn't do mornings."
)


def validate(line):
    assert line.strip() == line, "line must not have surrounding whitespace"
    assert "\n" not in line, "line must be a single line"
    assert len(line) <= 160, "line must be at most 160 characters"
    assert len(line) <= 155, "line must keep a safety margin under the limit"


def main():
    validate(LINE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
