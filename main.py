"""make.fun entry: "One Line: The Worst Advice You Ever Actually Followed".

Candidate lines considered (each <= 140 characters):

1. "'Just tighten it a quarter turn more,' Dad said under the sink. "
   "That quarter turn cost us the kitchen floor."
2. "'Be yourself,' she said, so on date one I showed her my spreadsheet "
   "of our future children's names."
3. "'Just ignore it, it'll go away,' Dad said about the check-engine "
   "light. Three weeks later: a $4,800 engine."
4. "'Say yes to everything for a month,' my therapist said. I now own "
   "a timeshare and a ferret named Gerald."
5. "'Buy the dip!' my coworker yelled, so I wired in my rent money. "
   "Rent was due Monday."

Adjudication against the judge criteria
(1 on-subject, 2 funny/wince, 3 specific advice + damage,
 4 original, 5 punch/rhythm):

- Candidate 1 wins. It quotes concrete advice, shows it followed
  literally (one extra quarter turn), and lands a concrete, costly
  damage in the final words (the kitchen floor). The plumbing angle
  is fresh, and the small cause / huge consequence gap produces the
  wince-laugh on first read.
- Candidate 2 is original and funny, but the damage is only implied
  (a doomed date) rather than stated, so it is weaker on criterion 3.
- Candidate 3 has explicit damage, but the ignored check-engine light
  is a stock angle many entrants will take, weakening criterion 4.
- Candidate 4 is vivid, but the "damage" is a whimsical list rather
  than one clear cost, and the advice is followed only loosely.
- Candidate 5 is the most predictable angle of all (crypto dip) and
  its cost is implied by the rent deadline instead of landed.

Chosen line: candidate 1, tightened in revision so the closing
"One quarter turn later" echoes the advice and lands the damage
("a new kitchen floor") harder in fewer words.
"""

import os

LINE = (
    "'Just tighten it a quarter turn more,' Dad said under the sink. "
    "One quarter turn later, we needed a new kitchen floor."
)


def main():
    # Gate validation: 1-140 characters, single line, not only whitespace.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    data = LINE.encode("utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        try:
            os.chmod("/output", 0o755)
        except OSError:
            pass
        path = "/output/entry.txt"
        with open(path, "wb") as f:
            f.write(data)
        os.chmod(path, 0o644)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "wb") as f:
            f.write(data)
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
