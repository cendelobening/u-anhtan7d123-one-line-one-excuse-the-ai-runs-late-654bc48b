"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse to /output/entry.txt.
Pure Python standard library only.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

EXCUSE = "Sorry I'm late - my out-of-office reply answered my alarm and told it I was unavailable."


def normalize(text):
    """Collapse runs of whitespace to single spaces and strip the ends."""
    return " ".join(text.split())


def validate(line):
    """Check the line against the competition gate before writing."""
    if not line.strip():
        raise SystemExit("excuse is empty or only whitespace")
    if any(c in line for c in ("\n", "\r")):
        raise SystemExit("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit("excuse must be 1-140 characters, got %d" % len(line))
    return line


def main():
    line = validate(normalize(EXCUSE))
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

    raw = OUTPUT_PATH.read_bytes()
    if raw.decode("utf-8") != line:
        raise SystemExit("read-back mismatch")
    print("wrote %d chars (%d bytes) to %s" % (len(line), len(raw), OUTPUT_PATH))


if __name__ == "__main__":
    main()
