"""Write one clean excuse for falling asleep in a meeting.

The line is built from its beats so the structure stays visible:
an apology, a precise doze-off time, the dream that the meeting
had adjourned, the waking handshake, and the boss's reply as the
final sting. The assembled line is checked against the kit gate
(one line, 1 to 160 characters) before it is written out.
"""

import os
import sys

MAX_CHARS = 160

APOLOGY = "Sorry"
DOZE_TIME = "10:07"
DREAM = "dreamed we'd adjourned"
WAKING_ACT = "woke up shaking my boss's hand"
BOSS_REPLY = "He said, 'We're on slide 4.'"


def build_line():
    """Assemble the excuse from its beats, in blurt-out order."""
    setup = f"{APOLOGY} — I dozed off at {DOZE_TIME}, {DREAM},"
    payoff = f"and {WAKING_ACT}."
    return f"{setup} {payoff} {BOSS_REPLY}"


BANNED_WORDS = ("damn", "hell", "crap", "stupid", "idiot")


def check_line(line):
    """Mirror the gate: single line, non-blank, at most 160 chars.

    Also keeps the brief's clean-language rule honest and confirms
    every beat survived assembly, so an edit cannot silently drop
    the timestamp, the handshake, or the boss's reply.
    """
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    lowered = line.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            raise ValueError(f"entry must stay clean, found {word!r}")
    for beat in (DOZE_TIME, DREAM, WAKING_ACT, BOSS_REPLY):
        if beat not in line:
            raise ValueError(f"entry lost a beat: {beat!r}")
    return line


def output_path():
    """Write to /output/entry.txt under the harness, else ./output."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = check_line(build_line())
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
