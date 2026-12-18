"""make.fun entry (revision): "One Line: The Worst Advice You Ever
Actually Followed" (slug
u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460).

Gate (sealed RULES.txt): /output/entry.txt must be UTF-8 text of
1-140 characters, not only white space, one line only.

Judge criteria, most important first (sealed brief):
1. One line telling the worst advice the writer ever actually
   followed; off-subject loses to any on-subject line.
2. Genuinely funny: a real laugh or wince on first read.
3. Specific: a concrete piece of advice and a hint of the damage,
   not a vague sentiment.
4. Original: a fresh angle other lines are unlikely to have taken.
5. Punch and rhythm: very few words to land the joke.

Why v1 is being replaced: v1 (a quarter-turn plumbing line ending
in a new kitchen floor) placed 2129/3858 in round 1. Its mechanism
was duplicated in the field -- the entry directly below it on the
round board is another plumber line -- so it bled on criterion 4,
and its damage ("needed a new kitchen floor") was a soft, unpriced
purchase with no ongoing wince, bleeding on criteria 2 and 3. The
neighbour directly above it wins with a concrete recurring cost and
an absurd constraint; that specificity is what this revision adds.

Candidate lines considered for this revision:

A. "'Surprise me,' I told the barber. My driver's license now
   shows a mullet, valid for eight more years."
B. "'Never apologize first,' my uncle said. I have not spoken to
   my brother in six years."
C. "'Fake it till you make it,' my manager said. I faked Excel
   for two years, then got promoted to teach it."

Adjudication against the sealed criteria:

- Candidate B loses on criteria 2 and 3. The advice is a vague
  sentiment rather than a concrete act, and the consequence is
  melancholy, not a wince-laugh: it reads as a sad confession,
  so a judge comparing for laughs drops it first.
- Candidate C loses on criteria 3 and 4. "Fake it till you make
  it" is a stock angle already present in the round-1 field (a
  neighbouring entry is built on exactly that mechanism), and its
  consequence inverts into a promotion, so the damage the brief
  asks for never clearly lands.
- Candidate A wins. The terrible advice lands in the first three
  words with no attribution throat-clearing (criteria 1 and 5),
  the act of following it is stated in the same breath, and the
  damage is concrete, visual and quantified: an official ID photo
  of a mullet that stays valid for eight more years, so the cost
  recurs instead of ending at the till (criteria 2 and 3). The
  barber/ID-photo angle appears nowhere among the round-1
  neighbours (plumber, reply-all, VLOOKUP, gym contract, wedding
  DJ, pawned ring), satisfying criterion 4. One punchline, and it
  lands on the final words.

Chosen line: candidate A, unchanged.
"""

import os
import re
import sys

LINE = (
    "'Surprise me,' I told the barber. "
    "My driver's license now shows a mullet, valid for eight more years."
)

# Gate bounds from the sealed scorer; the optimal interval keeps the
# line long enough to name advice + damage + punch, short enough to
# leave no room for filler (criterion 5).
GATE_MIN = 1
GATE_MAX = 140
OPTIMAL_MIN = 80
OPTIMAL_MAX = 130

FILLER_WORDS = {
    "just", "really", "very", "actually", "basically", "literally",
    "kind", "sort", "stuff", "things", "whatever", "somehow",
    "totally", "definitely", "obviously",
}

# Words that carry the damage hint criterion 3 requires.
DAMAGE_MARKERS = {
    "license", "mullet", "valid", "years", "cost", "paid", "lost",
    "stuck", "owe", "banned", "fired", "scar", "bill",
}

NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "ten", "eleven", "twelve", "hundred", "thousand",
}


def words_of(line):
    return re.findall(r"[a-z']+", line.lower())


def check_gate_chars(line):
    return GATE_MIN <= len(line) <= GATE_MAX


def check_gate_single_line(line):
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def check_optimal_interval(line):
    return OPTIMAL_MIN <= len(line) <= OPTIMAL_MAX


def check_hook_first_clause(line):
    # The quoted advice must open the line and close inside the
    # first clause, before any attribution or setup.
    m = re.match(r"^'([^']{1,40}),'", line)
    if not m:
        return False
    first_clause = line.split(".", 1)[0]
    return m.group(0) in first_clause


def check_no_throat_clearing(line):
    # No attribution verb may appear before the advice quote closes.
    m = re.match(r"^'[^']{1,40},'", line)
    if not m:
        return False
    head = line[: m.end()].lower()
    return not any(v in head for v in ("said", "told me", "advised"))


def check_one_punchline(line):
    # Exactly two sentences (advice, then damage), no semicolon
    # second beat, and no enumerating list of consequences.
    sentences = [s for s in line.split(".") if s.strip()]
    if len(sentences) != 2:
        return False
    if ";" in line:
        return False
    if line.count(",") > 2:
        return False
    return True


def check_no_filler(line):
    return not (set(words_of(line)) & FILLER_WORDS)


def check_required_elements(line):
    # Criterion 1 + 3: quoted concrete advice, first-person
    # confession that it was followed, and a damage hint carrying
    # a number.
    has_quote = re.search(r"'[^']+'", line) is not None
    ws = words_of(line)
    has_first_person = "i" in ws or "my" in ws
    has_damage = bool(set(ws) & DAMAGE_MARKERS)
    has_number = bool(set(ws) & NUMBER_WORDS) or any(
        ch.isdigit() for ch in line
    )
    return has_quote and has_first_person and has_damage and has_number


def check_damage_after_advice(line):
    # Criterion 3 ordering: the damage must land in the second
    # sentence, after the advice. A damage word inside the quoted
    # advice itself would spoil the turn before it happens.
    sentences = [s for s in line.split(".") if s.strip()]
    if len(sentences) != 2:
        return False
    first_ws = set(words_of(sentences[0]))
    second_ws = set(words_of(sentences[1]))
    return not (first_ws & DAMAGE_MARKERS) and bool(second_ws & DAMAGE_MARKERS)


def check_single_space_rhythm(line):
    # Criterion 5 rhythm: exactly one space after the sentence
    # stop and no double spaces anywhere; spacing artifacts read
    # as a stumble in a one-line joke.
    if "  " in line:
        return False
    return ". " in line and line.count(". ") == 1


def check_punch_lands_last(line):
    # The quantified kicker must sit in the final clause, with
    # nothing after it but the full stop, and it must close on a
    # duration word: the recurring-cost sting (criterion 2) is
    # that the damage keeps running, not a one-off price.
    tail = line.rstrip(".").rsplit(",", 1)[-1]
    tail_ws = words_of(tail)
    if not (set(tail_ws) & NUMBER_WORDS):
        return False
    return tail_ws[-1] in {"years", "months", "weeks", "days"}


VALIDATORS = [
    ("gate_chars_1_to_140", check_gate_chars),
    ("gate_single_line_utf8", check_gate_single_line),
    ("optimal_interval_80_to_130", check_optimal_interval),
    ("hook_in_first_clause", check_hook_first_clause),
    ("no_throat_clearing", check_no_throat_clearing),
    ("one_clean_punchline", check_one_punchline),
    ("no_filler_words", check_no_filler),
    ("required_elements_advice_damage_number", check_required_elements),
    ("damage_after_advice", check_damage_after_advice),
    ("single_space_rhythm", check_single_space_rhythm),
    ("punch_lands_last", check_punch_lands_last),
]


def validate(line):
    results = [(name, bool(fn(line))) for name, fn in VALIDATORS]
    failed = [name for name, ok in results if not ok]
    if failed:
        raise SystemExit("validators failed: " + ", ".join(failed))
    return results


def main():
    results = validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    print("chars:", len(LINE))
    print("validators passed:", len(results), "/", len(VALIDATORS))
    print("wrote:", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
