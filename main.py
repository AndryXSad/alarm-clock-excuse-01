"""Write the alarm clock's excuse note to entry.txt.

The note is one line in the clock's own voice: it rang on time, its owner
begged for five more minutes at every nine-minute snooze, and now the clock
finds itself writing the excuse it never agreed to write.
"""

import os

NOTE = (
    "He begged for five more minutes at 7:00, 7:09, 7:18 and 7:27; "
    "I'm an alarm clock, not his lawyer, yet here I am writing his excuse."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
