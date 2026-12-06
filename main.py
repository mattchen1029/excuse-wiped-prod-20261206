"""Write the excuse to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only white space. The line below is the
developer's first-second excuse after wiping the production database.

Why this line: it opens as a genuine blurted excuse ("I swear I only
ran it on staging"), it carries developer texture (staging vs prod,
a connection pointed at the wrong database), and the laugh turns at
the end, where staging turns out to have been pointing at prod all
along. The joke is complete inside the single line.
"""

import os
import sys

# One line, 93 characters. Must stay within the 1-140 gate, stay a
# single line, and stay an excuse for deleting the production database.
EXCUSE = (
    "I swear I only ran it on staging \u2014 "
    "staging just happened to be pointing at prod this morning."
)

MAX_CHARS = 140


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def checked_excuse() -> str:
    """Return the excuse, or raise if it would fail the gate."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main() -> int:
    try:
        text = checked_excuse()
    except ValueError as exc:
        return fail(str(exc))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Round-trip check: what the grader will read must be exactly
    # what we wrote, valid UTF-8, within the gate, and one line.
    with open(path, "rb") as f:
        raw = f.read()
    try:
        back = raw.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")
    if back != text + "\n":
        return fail("entry.txt round-trip mismatch")
    if not 1 <= len(back.strip()) <= MAX_CHARS:
        return fail("entry.txt fails the 1-140 character gate")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
