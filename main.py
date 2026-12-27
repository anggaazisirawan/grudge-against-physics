"""The umbrella files its incident report.

It does not deny flipping. It itemises the conditions it was flipped
under -- the gust, the sprint, the price tag -- and lets the owner
draw the obvious conclusion about who failed whom.
"""

import os
from pathlib import Path

OPENING = "In my defence, you opened me against a bus-stop gust"
MIDDLE = "sprinted for a 9 a.m. meeting"
CLOSING = "expected a $6 canopy to hold a grudge against physics"
MAX_CHARS = 200


def excuse() -> str:
    sentence = f"{OPENING}, {MIDDLE}, and {CLOSING}."
    # One sentence only: the sole full stop that ends a clause is the
    # final one ("9 a.m." carries its own, inside the meeting detail).
    assert sentence.endswith("physics.") and "\n" not in sentence
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"{len(sentence)} chars, gate is {MAX_CHARS}")
    for detail in ("bus-stop", "9 a.m.", "$6"):
        if detail not in sentence:
            raise ValueError(f"lost the specific detail: {detail}")
    return sentence


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    line = excuse()
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"umbrella's defence filed: {len(line)} characters")


if __name__ == "__main__":
    main()
