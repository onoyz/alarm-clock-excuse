"""The alarm clock's excuse, in its own voice.

Not a dead battery: it rang three times, at 6:30, 6:39 and 6:48,
got snoozed three times, and has now filed for witness protection.
It only beeps for people who respect boundaries.
"""

from pathlib import Path

EXCUSE = (
    "I rang at 6:30, 6:39 and 6:48; after the third snooze I filed "
    "for witness protection and now I only beep for people who "
    "respect boundaries."
)
LIMIT = 200
SPOT = Path("/output/entry.txt")


def check_excuse(text):
    """Hold the excuse to the bounty's single-line limit."""
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, limit {LIMIT}")
    if text.strip() != text:
        raise ValueError("excuse carries edge padding")
    if any(mark in text for mark in "\n\r\t"):
        raise ValueError("excuse must fit on one line")


def ring():
    check_excuse(EXCUSE)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(EXCUSE, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != EXCUSE:
        raise OSError("excuse on disk differs from the source")
    spare = LIMIT - len(EXCUSE)
    print(f"alarm excuse written: {len(EXCUSE)} chars, {len(EXCUSE.split())} words, {spare} spare")


if __name__ == "__main__":
    ring()
