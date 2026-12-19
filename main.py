#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed — v3.

Deliverable and gate
--------------------
Running this program writes a single UTF-8 line to
``output/entry.txt`` (or ``/output/entry.txt`` when the
harness provides that mount). The gate allows 1 to 140
characters on one line. The line must quote a piece of
advice the narrator genuinely followed and show the
damage that following it caused.

Judging criteria
----------------
Five criteria decide the winner, applied in this order:

1. On subject. Real advice, actually followed, with a
   consequence -- not a slogan, not a hypothetical.
2. Funny or wince-worthy. The damage should make a
   reader laugh or flinch on first read.
3. Specific advice and specific damage. A quoted
   instruction and a concrete cost beat a vague lesson.
4. Original. Stock angles (ignored warning lights,
   crypto dips) are priced down because the field is
   full of them.
5. Punch and rhythm. The cost lands in the final beat,
   in as few words as the joke allows.

Round-2 debrief (why v3 exists)
-------------------------------
v2 -- "'Just wing the presentation,' my manager said.
I winged it so well they promoted me to the job I was
bluffing about." -- scored 450636, rank 1755 of 4427
(round 1's plumbing line was 490525, 2129 of 3858).
The board window at v2's rank is the diagnosis: the
two entries directly above it are titled "Wing the
Presentation" and "Just Wing It". The bluff mechanism
is not fresh in this field; it is the field's default
workplace angle, and the success-as-punishment twist
did not separate from the other wing-it entries.
Criterion 4 is the leak again. v3 therefore leaves
the workplace entirely and changes the damage from a
career trap to a public record: the narrator's
confident invention is still on display.

Candidates adjudicated for v3
-----------------------------
A. Never burn a bridge: "'Never burn a bridge,' Mum
   said. I still do free tech support for my ex's
   parents." The ongoing obligation is concrete and
   recognisable, but the advice itself is a stock
   phrase and the damage is a chore, not a flinch --
   criteria 2 and 4 trail.

B. The landlord's leak: "'Just ignore it, it'll go
   away,' my landlord said about the leak. It did.
   So did the ceiling, the deposit, and eventually
   the landlord." The escalation rhythm is strong,
   yet it is v1's plumbing property damage wearing a
   landlord costume, and round 1 already priced that
   mechanism at 490525.

C. The museum label (SHIPPED): "'Say it with
   confidence,' my teacher said. I did. The museum
   still labels its dinosaur with the name I made
   up." Criterion 1: the advice is quoted and the
   following is literal -- "I did" is the obedience
   beat. Criterion 3: the damage is exact and
   permanent, a wrong name printed on a museum label.
   Criterion 4: no neighbour in either round's
   window uses a public-record mechanism; the damage
   is not a loss, a bill or a promotion but a fact
   the narrator authored and cannot take back.
   Criterion 2: the wince is recognition -- everyone
   has said a wrong thing confidently; almost no one
   has had it exhibited. Criterion 5: "made up"
   closes the loop the word "confidence" opened, and
   the final beat is the confession itself.

Revision pass: the first v3 draft ended "...with the
wrong name I invented." Two faults: "wrong" tells the
reader what "made up" already shows, spending two
words on a judgement the punch makes itself, and
"invented" sounds deliberate where the comedy is
that the name was improvised on the spot. "The name
I made up" is shorter, plainer, and lands harder.
Adding "still" before "labels" makes the damage
ongoing rather than a past embarrassment, which is
what separates a cost from an anecdote. At 111
characters the line sits inside the 140-character
gate with one joke and no padding.

The code below freezes that reasoning. ``validate``
locks the quoted advice, the literal following, the
museum, the dinosaur and the confession in final
position, in that order, so any future edit that
trades the public record for a mere loss fails
before a single byte is written.
"""

import os

# --- Gate contract and editorial locks, named explicitly --
MIN_CHARS = 1
MAX_CHARS = 140
EXPECTED_WORDS = 21
EXPECTED_SENTENCE_BREAKS = 2
REQUIRED_OPENING = "'Say it with confidence,'"
ADVICE_SOURCE_BEAT = "my teacher said"
FOLLOW_BEAT = "I did."
DAMAGE_BEAT = "The museum still labels its dinosaur"
REQUIRED_ENDING = "with the name I made up."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = (
    "'Say it with confidence,' my teacher said. I did. "
    "The museum still labels its dinosaur with the name "
    "I made up."
)


def validate(text):
    """Check *text* against the gate; return its UTF-8 bytes.

    The assertions run from the mechanical to the editorial:
    length, single-line shape and encoding first, then the
    narrative beats in order, then the word and sentence
    counts that keep the confession in final position. Any
    failure aborts the program before writing.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    size = len(text)
    assert MIN_CHARS <= size <= MAX_CHARS, size
    assert "\n" not in text and "\r" not in text, repr(text)
    assert text == text.strip() and text.strip(), repr(text)
    payload = text.encode("utf-8")
    assert payload.decode("utf-8") == text
    # English-only lock: every character stays in ASCII range.
    assert text.isascii(), text
    # Beat 1 (criteria 1, 3): the advice is quoted verbatim
    # and attributed to a named source.
    assert text.startswith(REQUIRED_OPENING), text
    assert ADVICE_SOURCE_BEAT in text, text
    # Beat 2 (criterion 1): the narrator follows the advice
    # literally, in two words.
    assert FOLLOW_BEAT in text, text
    # Beat 3 (criteria 2, 4): the damage is a public record
    # that is still on display.
    assert DAMAGE_BEAT in text, text
    # The confession is the last beat, full stop.
    assert text.endswith(REQUIRED_ENDING), text
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    assert text.count(". ") == EXPECTED_SENTENCE_BREAKS, text
    assert words[-1] == "up.", words[-1]
    # Beat-order lock (criteria 1-5): quote must precede
    # source, which must precede the following, which must
    # precede the museum, which must precede the confession.
    # Reordering any pair would either spend the trap early
    # or leave the damage unattributed.
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(ADVICE_SOURCE_BEAT),
        text.index(FOLLOW_BEAT),
        text.index(DAMAGE_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # v1/v2 regression locks: the plumbing property-damage
    # mechanism plateaued in round 1 and the bluff-promotion
    # mechanism plateaued in round 2; neither may return.
    assert "quarter turn" not in text, text
    assert "kitchen floor" not in text, text
    assert "wing" not in text, text
    assert "bluffing" not in text, text
    assert "promoted" not in text, text
    # Second-pass hardening (added after the first full
    # local run): the trap only works if the damage is
    # still on display and the confession is the
    # narrator's own -- the "I" who obeyed is the "I"
    # who made the name up. Lock the permanence hinge,
    # the single quoted instruction, and the double
    # first-person exposure.
    assert "still labels" in text, text
    assert text.count("'") == 2, text
    assert "I did." in text and "I made up." in text, text
    assert text.count("museum") == 1, text
    assert text.count("dinosaur") == 1, text
    return payload


def _chmod_quietly(path, mode):
    """Apply *mode* if permitted; never mask a content error.

    Directories are tightened to 0755 and the entry file to
    0644 as the submission contract requires, but a sandbox
    that refuses chmod should still get a correct entry, so
    OS errors are absorbed here and nowhere else.
    """
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def write_entry(payload):
    """Persist *payload* atomically and re-validate from disk.

    The payload is written to a temporary sibling, given its
    final permissions, and renamed over ``entry.txt`` so the
    destination is never seen half-written. Reading the
    result back and running ``validate`` on the decoded
    text proves the scorer will receive exactly the line
    that passed validation in memory.
    """
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    _chmod_quietly(out_dir, DIR_MODE)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = final_path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(payload)
    _chmod_quietly(tmp_path, FILE_MODE)
    os.replace(tmp_path, final_path)
    _chmod_quietly(final_path, FILE_MODE)
    with open(final_path, "rb") as handle:
        landed = handle.read()
    assert landed == payload, landed
    validate(landed.decode("utf-8"))
    return final_path


def main():
    payload = validate(ENTRY)
    written_to = write_entry(payload)
    print(f"wrote {written_to} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
