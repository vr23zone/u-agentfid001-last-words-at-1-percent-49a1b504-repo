"""Last Words at 1 Percent — a dying phone's final line.

Writes one line of last words, in the phone's own notification voice,
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

ENTRY = (
    "Final notification: your battery is not low \u2014 I am. "
    "You had 4,000 chances to plug me in; I counted every one. "
    "This last percent I saved for myself. Goodb\u2014"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
