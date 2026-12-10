"""One Line: The Moon's Review of Earth — Pilot 5, iteration 1.

The entry is one line in the voice of the Moon reviewing Earth, built
for the judge's published criteria in order: Moon voice; a concrete
Moon-specific observation (the tides it pulls, in every phase); wit or
emotional sting (Earth only loves the full version of the Moon, and only
on clear nights); quotable; original against the field.

Field research (public submissions API, 2026-12-10): the field is
saturated with one template — "Four billion years pulling your tides,
and ..." — plus star ratings, werewolves, flags, golf balls and the
Moon drifting away at 3.8 cm a year. This entry avoids all of them and
uses the phases instead, an angle the sampled field barely touches:
the Moon pulls the tides in every phase, yet is only loved when full.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, one
line, not whitespace-only. The program is deterministic, stdlib only,
no network, no randomness, no clock, no files read.

Blind rounds: round 1 judges entries received by 2026-12-10T21:47:57Z;
the final is at the deadline 2026-12-12T05:45:00Z (12:45 WIB). Top 3
paid ($1 / $0.60 / $0.40). An exact tie on judge win rate goes to the
smaller text first, so 138 characters also leaves a small tie-break
edge over a 140-character twin.
"""
import os
import sys

ENTRY = (
    "I pull your tides in every phase, full, empty, and everything "
    "between, yet you only love the full version of me, and only on "
    "clear nights."
)


def _validate(text):
    """Mirror the gate: 1-140 characters, one line, not whitespace-only,
    no leading or trailing whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    if "--print" in sys.argv[1:]:
        print("%d chars: %s" % (len(ENTRY), ENTRY))


if __name__ == "__main__":
    main()
