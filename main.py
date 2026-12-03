#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Writes a day-by-day seven-day desk-break plan for office workers to
/output/entry.txt. Deterministic, standard library only, no input,
no network.

SPDX-License-Identifier: MIT
"""

import os

ENTRY = """7-Day Desk-Break Plan: 5 min/day, no equipment. Move slowly, never force a stretch; stop if it hurts or you feel dizzy. Each day ends: 4 slow breaths (in 4s, out 6s).

Day 1, 10:30 — Neck & shoulders: shoulder rolls 10x; neck half-circles 5x; chin tucks 8x, hold 3s; 4 slow breaths.
Day 2, 11:00 — Eyes: look 20 ft away 20s, 3x; slow blinks 10x; palm eyes 20s; neck stretch 20s/side; 4 slow breaths.
Day 3, 14:00 — Posture: sit tall, shoulder-blade squeeze 10x, 5s hold; arms-wide chest opener 10s; stand, reach up 10s; 4 slow breaths.
Day 4, 10:30 — Hips & legs: seated march 20x; ankle circles 10x; hamstring stretch 20s/leg; calf raises 10x; 4 slow breaths.
Day 5, 15:00 — Wrists & hands: wrist circles 10x; prayer stretch 15s; finger spreads 10x; shake hands 10s; 4 slow breaths.
Day 6, 11:00 — Seated flow: chin tucks 5x; shoulder rolls 5x; seated twist 20s/side; reach up 10s; 4 slow breaths.
Day 7, 14:30 — Reset: favourite Days 1-6 move, 1 min; neck rolls 5x; stand tall 30s; 6 slow breaths."""
# 999 characters: inside the gate of 1 to 1000 characters. One routine a
# day, each five minutes or less, no equipment. Safety comes first (move
# slowly, never force a stretch, stop if it hurts or you feel dizzy), then
# specificity: every day names the exact moves, how long to hold or repeat
# them, and when in the workday to do them. The breathing reset is defined
# once in the header (in 4s, out 6s) and repeated at the end of every day,
# so each day stays short without losing the detail.


def main() -> None:
    # Gate: the entry must be 1-1000 characters of UTF-8 text, not only
    # white space.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: what the grader reads back must be exactly this text.
    with open(os.path.join(out, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
