"""One line from a houseplant that has given up.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, one line,
1-160 characters, nothing else. Judge brief, in order: the
plant has given up; clearly the plant speaking, with a specific
grievance only a houseplant would have (watering, light, being
moved, being talked to, the new plant); anyone who has killed a
houseplant feels accused immediately; deadpan and resigned, no
winking, no stage directions; compact and clean. Generic thirst
complaints with no twist lose. Drafts below are scored in that
order; the new-plant grievance is the least-used angle, and the
mister-versus-hallway contrast accuses without explaining.
"""

import os

# (line, given_up, plant_grievance, accused, deadpan, compact)
DRAFTS = [
    (
        "You talk to me like a friend and water me like a rumour.",
        4, 5, 5, 5, 5,
    ),
    (
        "I dropped three leaves this week and you called it autumn.",
        4, 4, 5, 5, 5,
    ),
    (
        "Please stop rotating me toward the light you keep "
        "closing the curtains on.",
        3, 5, 4, 4, 4,
    ),
    (
        "You named me, then left me in the hallway to think "
        "about what I had done.",
        4, 5, 5, 4, 4,
    ),
    (
        "Water me when you remember; I have already made my "
        "peace with the hallway.",
        5, 5, 4, 5, 5,
    ),
    # Second pass: the hallway draft wins on given-up, the fern
    # angle wins on accused. Merging them keeps both -- the mister
    # is the physical hook, the peace is the resignation, and no
    # word explains the joke.
    (
        "The new fern gets misted twice a day; I have made my "
        "peace with the hallway.",
        5, 5, 5, 5, 5,
    ),
]

WEIGHTS = (32, 16, 8, 4, 2)


def pick():
    ranked = sorted(
        DRAFTS,
        key=lambda d: (
            sum(w * s for w, s in zip(WEIGHTS, d[1:])),
            -len(d[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(pick())


if __name__ == "__main__":
    main()
