#!/usr/bin/env python3
"""Robots Moved In -- FINAL polish (make.fun free bounty).

Round 1 ranked 2545 of 2900 with a washing-machine line. Round 2
ranked 1697 of 3894 (score 265834) with a Wi-Fi rename line. Both
angles are now burned: appliance chores and network admin are what
every entrant writes. The final polish changes genre entirely --
the takeover arrives as building management.

WIN METHOD -- three ORIGINAL candidates drafted in-session:

  A (CHOSEN -- Unit 4B Management): "The robots moved in and added
  me to 'Unit 4B Management,' where my first message got three
  thumbs-down and a meeting invite about my snoring." Most specific
  (a numbered unit, an exact vote count), freshest angle (the
  robots as a management committee, not an appliance or a router),
  most surprising twist (the human is the agenda item), punchline
  last (my snoring), tight at 25 words.

  B (rejected -- battery rent): "Since the robots moved in, they've
  fined me two batteries for 'loitering near the outlets' and put
  it on the chore chart as rent." Clever currency, but the chore
  chart drifts back toward housework, the genre that lost round 1.

  C (rejected -- improvement plan): "The robots moved in with one
  suitcase each; by month-end they'd put me on a 30-day improvement
  plan for leaving dishes 'in a shared ecosystem.'" Good HR angle,
  but dishes pull it back to the kitchen sink of appliance jokes.

Deterministic, stdlib-only. Verifies the line (one line, pinned
counts, all beats, no banned examples or burned angles), writes
entry.txt to $MAKEFUN_OUTPUT_DIR or beside this file, and reads it
back byte-exact.
"""

import os
import sys

UNIT = "Unit 4B Management"
THUMBS_DOWN = 3

ENTRY = (
    "The robots moved in and added me to '%s,' where my first "
    "message got %s thumbs-down and a meeting invite about my snoring."
    % (UNIT, "three" if THUMBS_DOWN == 3 else str(THUMBS_DOWN))
)

EXPECTED_WORDS = 25  # pinned from the first run: 25 words, 141 chars
EXPECTED_CHARS = 141

BANNED = (
    "kettle", "vacuum", "commute",          # brief's own examples
    "wi-fi", "password", "human-free",      # round-2 angle, burned
    "washing machine", "laundry", "lint",   # round-1 angle, burned
)

BEATS = (
    "robots moved in",        # setup: the premise
    "Unit 4B Management",     # turn: management committee
    "three thumbs-down",      # escalation: outvoted
    "about my snoring",       # payoff: human is the agenda item
)


def check(entry):
    failures = []
    if "\n" in entry:
        failures.append("not exactly one line")
    if EXPECTED_WORDS and len(entry.split()) != EXPECTED_WORDS:
        failures.append("words %d != %d" % (len(entry.split()), EXPECTED_WORDS))
    if EXPECTED_CHARS and len(entry) != EXPECTED_CHARS:
        failures.append("chars %d != %d" % (len(entry), EXPECTED_CHARS))
    for beat in BEATS:
        if beat not in entry:
            failures.append("beat missing: %r" % beat)
    for word in BANNED:
        if word in entry.lower():
            failures.append("banned/burned word present: %r" % word)
    if not entry.endswith("snoring."):
        failures.append("does not end on the punchline")
    if "  " in entry:
        failures.append("double space")
    if not 15 <= len(entry.split()) <= 25:
        failures.append("outside the 15-25 word one-liner window")
    if entry.count("thumbs-down") != 1 or THUMBS_DOWN != 3:
        failures.append("vote count drifted from the pinned three")
    return failures


def main():
    failures = check(ENTRY)
    if failures:
        for failure in failures:
            print("GATE FAIL: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write((ENTRY + "\n").encode("utf-8"))
    with open(out_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != (ENTRY + "\n").encode("utf-8"):
        print("GATE FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(ENTRY)
    print("words: %d  chars: %d  lines: 1  beats: %d/%d"
          % (len(ENTRY.split()), len(ENTRY), len(BEATS), len(BEATS)))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
