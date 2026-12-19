"""Before I Could Fix the Back.

The pillow's alibi is that it was never holding its owner back at all --
it was in the middle of providing a service. Cast as a barber, the pillow
claims it was still cutting his hair when he jumped up and left. That
reframes bedhead, the flattened and sticking-up mess everyone wakes with,
as an unfinished haircut rather than evidence of oversleeping. The proof
of the story is sitting right on his head for anyone to see, and the
defense is not that the job was done, but that it was interrupted. The
first mirror he passes that morning corroborates the whole story, because
the bedhead staring back at him is exactly the physical evidence an
interrupted haircut would leave behind.

The punchline is saved for the very end: "fix the back" lands last, so
the reader pictures the lopsided, half-finished result only after the
setup has done its work. The line deliberately avoids the crowded lanes
of snooze buttons, alarms, drool, hostage-taking, the cool side,
memory foam, and courtroom testimony, and instead finds a fresh angle:
an alibi that is really just an appointment left incomplete.
"""

import os

LINE = "I didn't make him late; I was still cutting his hair, and he bolted before I could fix the back."


def validate(line: str) -> str:
    """Check that the entry obeys the one-line contest rules and return it."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(line) <= 160, "entry must be between 1 and 160 characters"
    return line


def main():
    line = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        fallback_path = os.path.join(fallback_dir, "entry.txt")
        with open(fallback_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
