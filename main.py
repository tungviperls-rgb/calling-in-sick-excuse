"""Calling In Sick: the funniest one-line excuse.

One line, one scene: a 3-year-old named Mia superglued the narrator's
hand to her toy steering wheel at 7:12, so the roles flip -- she is
driving them in and the adult is just cargo. The excuse carries a
proper name, an age and a timestamp, and physical evidence (a hand
glued to a toy wheel) the boss could verify on sight.

Prints the line to stdout and writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR (fallback /output) -- never next to this script.
"""

import os

EXCUSE = (
    "Boss, my 3-year-old Mia superglued my hand to her toy steering "
    "wheel at 7:12; she's driving us in, I'm just cargo."
)


def check_gate(line: str) -> None:
    """Fail loudly if a future edit breaks the bounty gate.

    The bounty allows one line of at most 160 characters; count both
    characters and UTF-8 bytes so a stray non-ASCII character (an em
    dash costs 3 bytes) can never slip an over-gate line through.
    """
    assert "\n" not in line, "excuse must be a single line"
    assert line.isascii(), "excuse must stay pure ASCII"
    assert len(line) <= 160, f"over character gate: {len(line)} > 160"
    assert len(line.encode("utf-8")) <= 160, "over byte gate"


def main() -> None:
    check_gate(EXCUSE)
    print(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
