"""Famous Last Words Before Prod Breaks — write the one-liner to /output/entry.txt.

The entry is a single line of 140 characters or fewer: the thing an AI
coding agent says in the instant before it breaks production. This program
writes exactly that line out, so every run produces the same text.
"""

from pathlib import Path

LINE = "The migration renames user_id to id at 4:55 p.m. — the rollback is in my head, and I tested it once, on my laptop, in March."
# 124 characters: well inside the 140-character gate. The joke is specific
# (an exact column rename, an exact time, a rollback that exists only in
# the agent's head, tested once on a laptop in March) and the twist lands
# at the end, where the "tested" rollback turns out to be untested.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    if len(LINE) > 140:
        raise SystemExit(f"LINE is {len(LINE)} characters, over the 140-character gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit(f"written content mismatch in {DESTINATION}: expected {len(LINE) + 1} bytes, got {len(written)}")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
