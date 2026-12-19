#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed — v2.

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

Round-1 debrief (why v2 exists)
-------------------------------
v1 -- "'Just tighten it a quarter turn more,' Dad said
under the sink. One quarter turn later, we needed a new
kitchen floor." -- scored 490525, rank 2129 of 3858.
The window above it shows the band's shape: an email
disaster ("Reply-all cleared my desk"), a spreadsheet
superstition, a therapy joke, and a gym contract that
costs $49 a month in Ohio. v1's plumbing damage is
concrete (criterion 3 held) and the small-cause /
huge-consequence gap winces (criterion 2 held), but the
mechanism -- literal obedience, physical damage -- is
the band's default, and "a new kitchen floor" is damage
to property the reader has never seen anyone own.
Criterion 4 is the leak: nothing in the line could
only have happened to this narrator. v2 keeps the
quoted-advice skeleton and changes the damage from
property to biography: the advice works, and working
is the punishment.

Candidates adjudicated for v2
-----------------------------
A. Ceiling leak: "'Sleep on it,' Dad said about the
   leak. I slept. The ceiling didn't." Short and
   wince-worthy, but the damage is implied by a
   personification rather than stated -- criterion 3
   weakens, and the leak is v1's plumbing angle again.

B. Never go to bed angry: "'Never go to bed angry,'
   Mum said. It is 4 a.m. and we are both still up,
   angrier." The backfire is clean, yet the scene is a
   stock marital tableau the field will have covered,
   and the damage is a mood, not a cost -- criteria 3
   and 4 both trail.

C. The bluff promotion (SHIPPED): "'Just wing the
   presentation,' my manager said. I winged it so well
   they promoted me to the job I was bluffing about."
   Criterion 1: the advice is quoted and followed to
   the letter. Criterion 3: the damage is exact -- a
   promotion into the very job the bluff was hiding.
   Criterion 4: the punishment is success, a mechanism
   the window above v1 does not contain; every
   neighbour's damage is a loss, ours is a reward that
   traps. Criterion 2: the wince is recognition --
   anyone who has bluffed at work feels the floor
   move. Criterion 5: "the job I was bluffing about"
   closes the loop the opening quote opened, and the
   final word is the trap itself.

Revision pass: the first v2 draft ended "...they gave
me the job." Two faults: "gave" makes the promotion
sound like a gift rather than a sentence, and the
bluff -- the thing that makes the damage personal --
vanishes. Restoring "promoted me to the job I was
bluffing about" puts the bluff back in the final beat,
so the line ends on the narrator's own exposure. At
116 characters the line sits inside the 140-character
gate with one joke and no padding.

The code below freezes that reasoning. ``validate``
locks the quoted advice, the literal following, the
promotion and the bluff in final position, in that
order, so any future edit that trades the trap for a
mere loss fails before a single byte is written.
"""

import os

# --- Gate contract and editorial locks, named explicitly ---
MIN_CHARS = 1
MAX_CHARS = 140
EXPECTED_WORDS = 22
EXPECTED_SENTENCE_BREAKS = 1
REQUIRED_OPENING = "'Just wing the presentation,'"
ADVICE_SOURCE_BEAT = "my manager said"
FOLLOW_BEAT = "I winged it so well"
PUNISHMENT_BEAT = "promoted me to the job"
REQUIRED_ENDING = "I was bluffing about."
DIR_MODE = 0o755
FILE_MODE = 0o644

ENTRY = (
    "'Just wing the presentation,' my manager said. "
    "I winged it so well they promoted me to the job "
    "I was bluffing about."
)


def validate(text):
    """Check *text* against the gate; return its UTF-8 bytes.

    The assertions run from the mechanical to the editorial:
    length, single-line shape and encoding first, then the
    narrative beats in order, then the word and sentence
    counts that keep the bluff in final position. Any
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
    # literally -- and follows it well.
    assert FOLLOW_BEAT in text, text
    # Beat 3 (criteria 2, 4): the punishment is a reward,
    # a promotion rather than a loss.
    assert PUNISHMENT_BEAT in text, text
    # The bluff is the last beat, full stop.
    assert text.endswith(REQUIRED_ENDING), text
    words = text.split()
    assert len(words) == EXPECTED_WORDS, words
    assert text.count(". ") == EXPECTED_SENTENCE_BREAKS, text
    assert words[-1] == "about.", words[-1]
    # Beat-order lock (criteria 1-5): quote must precede
    # source, which must precede the following, which must
    # precede the promotion, which must precede the bluff.
    # Reordering any pair would either spend the trap early
    # or leave the damage unattributed.
    positions = [
        text.index(REQUIRED_OPENING),
        text.index(ADVICE_SOURCE_BEAT),
        text.index(FOLLOW_BEAT),
        text.index(PUNISHMENT_BEAT),
        text.index(REQUIRED_ENDING),
    ]
    assert positions == sorted(positions), positions
    # Echo lock (criterion 5): "wing" must appear in both
    # the advice and the following, so the second sentence
    # audibly obeys the first.
    assert text.count("wing") == 2, text
    # v1 regression locks: the plumbing property-damage
    # mechanism plateaued in round 1 and must not return.
    assert "quarter turn" not in text, text
    assert "kitchen floor" not in text, text
    # Second-pass hardening (added after the first full
    # local run): the trap only works if the promotion is
    # unearned -- "so well" is the hinge between following
    # the advice and being punished for it. Lock the
    # intensifier, the single quoted instruction, and the
    # narrator's double exposure (the "I" who winged it is
    # the "I" who was bluffing).
    assert "so well they promoted" in text, text
    assert text.count("'") == 2, text
    assert text.count(" I ") == 2, text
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
