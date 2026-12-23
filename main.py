#!/usr/bin/env python3
"""Empty mug, 3 PM: one text, 160 characters.

Five candidates are scored against the published judge brief: a
text message from an empty desk mug at 3 PM begging its owner for
an afternoon refill -- thirsty, a little dramatic, stuck at a desk,
with the laugh carried by the last words. The winner is written to
/output/entry.txt, with a local entry.txt copy beside this file.
"""
import os
import re

GATE_MAX = 160

# The desk world a mug is trapped in all afternoon.
DESK = ["standup", "office plant", "keyboard", "bottle", "meetings",
        "kettle", "desk"]
# A specific history of neglect beats a generic "I'm empty".
NEGLECT = ["empty since", "cold sip", "coffee fumes", "zero coffee",
           "still empty"]
# Punchline words: credit only when they land late in the line.
LATE_TWIST = ["decorative", "kettle", "charging rent",
              "plant's water", "abandoned me"]

CANDIDATES = [
    ("3:04 PM. It's your mug, empty since the standup with one "
     "cold sip and a grudge. Refill me before I text the kettle."),
    ("Hey. 3 PM check-in from your mug: still empty, still on this "
     "desk, now emotionally available to the office plant's water."),
    ("It's 3 PM and I'm running on coffee fumes and desk dust; one "
     "refill and I'll stop telling your keyboard you abandoned me."),
    ("Urgent, 3 PM: your mug, empty since 9:40, needs a refill "
     "before you hydrate from that bottle like I was just "
     "decorative."),
    ("3 PM. Your mug here. I have seen three meetings and zero "
     "coffee; bring a refill or I start charging rent."),
]


def score(text):
    """Score one mug text against the judge brief."""
    low = text.lower()
    points = 0
    # On subject first: 3 PM, the mug itself, an explicit refill ask.
    if re.search(r"3(:\d\d)?\s*pm", low):
        points += 8
    if "mug" in low:
        points += 6
    if "refill" in low:
        points += 8
    if "empty" in low:
        points += 5
    # A clock reading for the neglect makes the scene concrete.
    if re.search(r"empty since \d", low):
        points += 6
    # Desk detail and a specific history of being ignored.
    points += 4 * sum(1 for word in DESK if word in low)
    points += 5 * sum(1 for word in NEGLECT if word in low)
    # The laugh must be carried by the final third of the text.
    tail = low[len(low) * 2 // 3:]
    points += 7 * sum(1 for word in LATE_TWIST if word in tail)
    points += max(0, (GATE_MAX - len(text)) // 16)
    if len(text) > GATE_MAX or "\n" in text:
        points -= 100
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= GATE_MAX
    assert "\n" not in winner
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        path = os.path.join(here, "entry.txt")
    with open(os.path.join(here, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(f"scores: {[score(c) for c in CANDIDATES]}")
    print(f"lengths: {[len(c) for c in CANDIDATES]}")
    print(f"winner: {len(winner)} chars -> {path}")
    print(winner)


if __name__ == "__main__":
    main()
