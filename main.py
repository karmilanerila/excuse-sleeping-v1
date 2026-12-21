"""Two alarms, zero witnesses willing to talk (112 characters).

Writes the single excuse line to entry.txt under the output folder
the harness names, refusing anything outside the 140-character gate.
"""

import os
import pathlib

EXCUSE = (
    "I set two alarms for 6:30: one to wake me, one to witness that "
    "the first tried. Both have agreed not to testify."
)
LIMIT = 140


def gate_ok(text):
    """True when text is one short, non-blank line within the limit."""
    return (
        isinstance(text, str)
        and 0 < len(text) <= LIMIT
        and text == text.strip()
        and "\n" not in text
        and "\r" not in text
    )


def destination():
    """Where entry.txt belongs: the harness folder, else beside us."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = pathlib.Path(named) if named and os.path.isdir(named) else pathlib.Path(".")
    return folder / "entry.txt"


def emit():
    if not gate_ok(EXCUSE):
        raise SystemExit("excuse fails the one-line gate")
    target = destination()
    payload = EXCUSE.encode("utf-8")
    staging = target.with_suffix(".part")
    staging.write_bytes(payload)
    os.replace(staging, target)
    if target.read_bytes() != payload:
        raise SystemExit("entry.txt did not round-trip")


if __name__ == "__main__":
    emit()
