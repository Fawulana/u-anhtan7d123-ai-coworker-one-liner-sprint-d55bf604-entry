"""AI Coworker One-Liner Sprint entry.

Writes one fixed funny line about working with an AI coworker to
/output/entry.txt. Deterministic, offline, standard library only.
"""

import os

# The one-liner. "Yes-or-no" promises a one-word answer, which sharpens
# the contrast with the over-formatted reply; "homework" lands last as
# the surprise. Kept well inside the 1-120 character gate.
LINE = (
    "I asked my AI coworker a yes-or-no question and got a 12-step "
    "framework, three emojis, and homework."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
