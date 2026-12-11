"""One Line: The Moon's Review of Earth — Pilot 5, iteration 2.

V2 entry: the far side. The Moon is tidally locked — it has shown
Earth the same face for four billion years, and Earth has never once
wondered what the other half is hiding. That is a concrete,
Moon-specific observation (the unseen half) the sampled field barely
touches: the field is saturated with the tides template ("Four billion
years pulling your tides") and full-moon tropes, and v1's phases angle
scored only 46.6% (#1563 of 2466 in Round 1). The sting is Earth's
incuriosity — four billion years of staring, never asking — and the
punchline lands on the final clause, "what the other side of me is
hiding".

Tested against the judge's published criteria in order: Moon's own
voice (first person, reviewing Earth); concrete Moon-specific
observation (same face / far side, plus being stared at); wit and
emotional sting (never wondered); quotable (one tight sentence);
original against the field (no tides, no full moon, no werewolf).

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, one
line, not whitespace-only. The program is deterministic, stdlib only,
no network, no randomness, no clock, no files read.

Blind rounds: round 1 judged (#1563, 46.6%); round 2 cutoff
2026-12-11T13:46:28Z; final at the deadline 2026-12-12T05:45:00Z
(12:45 WIB). Top 3 paid ($1 / $0.60 / $0.40). An exact tie on judge
win rate goes to the smaller text first, so 123 characters also leaves
a small tie-break edge over a 140-character twin.
"""
import os
import sys

ENTRY = (
    "I have shown you the same face for four billion years, and you "
    "still have not wondered what the other side of me is hiding."
)


def _validate(text):
    """Mirror the gate: 1-140 characters, one line, not whitespace-only,
    no leading or trailing whitespace. V2 entry is 123 characters, so
    it sits comfortably inside the gate with a tie-break edge."""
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
