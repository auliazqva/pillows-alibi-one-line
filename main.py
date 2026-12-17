#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Task: one funny line in English, up to 160 characters, spoken by a pillow
defending itself for making its owner late. Judged pairwise on (in order):
being a pillow's defence, an unexpected punchline, a distinct pillow voice
(grudges, logic, nerve), immediate clarity, and a single crisp line with no
padding or second weaker joke. Wordplay for its own sake does not count.

Workshop
--------
Angles explored: courtroom alibi with physical evidence (drool, a head's
weight); relationship grudges (flipped for the cold side, about to be
replaced by a cooling-gel model, punched into shape); labour dispute
(eight hours of unpaid neck support); conspiracy (alarm, blanket, snooze
button as accomplices); dream hostage. Stock lines were penalised hard:
"five more minutes", "you looked comfy", "the alarm didn't go off",
"memory foam remembers" on its own, and a bare "cold side" joke.

16 candidates, scored humor / originality / pillow voice / clarity (of 10),
stock material penalised:

 1. "Your Honor, I held his head for eight hours and he still calls ME
    the dead weight."                                        6/5/7/8
 2. "I didn't trap him; he drooled on me, snored in my face, then called
    our eight-hour hostage situation 'oversleeping.'"        9/9/9/9
 3. "Blame the alarm: it screamed once and quit. I've been silently
    absorbing his drool since 2019."                         7/7/8/7
 4. "He flipped me for the cold side at 6:58. I simply filed that under
    'one more hour.'"                                        8/7/8/9
 5. "I am memory foam. I remember every 2 a.m. snack, every snore — and
    I chose silence. You're welcome."                        6/4/7/8
 6. "He punched me into shape, buried his face in me, and now acts
    surprised I kept the receipt: his drool."                7/8/8/8
 7. "I wasn't holding him down. I was performing eight hours of unpaid
    neck support and he ghosted his own alarm."              7/8/9/8
 8. "Objection: he set nine alarms. I only had to outlast a man who
    negotiates with himself in his sleep."                   8/7/7/9
 9. "He calls it late; I call it the first time all week he stopped
    drooling on me long enough to be vertical."              7/7/8/7
10. "The blanket did it. I was just the soft surface his alibi landed
    on — check the drool pattern."                           6/7/6/8
11. "I let him sleep in because he finally stopped using me as a phone
    stand, tissue, and emotional support brick."             7/8/8/7
12. "He threatened to replace me with a 'cooling gel' model, so yes, I
    showed him what loyalty feels like."                     7/9/9/7
13. "My client—me—was fluffed, punched, and drooled on. If that's not
    self-defense, check the pillowcase."                     7/8/8/8
14. "He hit snooze so often I assumed 'late' was the appointment and I
    was just the venue."                                     8/8/7/9
15. "I didn't make him late. I kept his head from rolling into Monday,
    and Monday arrived anyway."                              6/6/6/8
16. "For six years I've taken his snores point-blank. This morning, I
    finally took the morning off too."                       7/6/8/8

Finalists were then played off pairwise, judge-style. The cold-side line
(#4) has a petty motive but leans on a stock beat and its "temperature
control" tag is a second, weaker joke. The cooling-gel line (#12) is the
most original grudge but leaves the lateness to inference. The snooze
venue (#14) is crisp but the pillow is passive scenery, not a defendant.
The hostage line (#2) wins on every criterion at once: the pillow is
plainly defending itself, "hostage situation" reframes oversleeping as a
crime scene, and the drool makes the voice unmistakably a pillow's.

Revision of the winner: "Objection:" opens in the pillow's own courtroom
voice, "snored in my face" is cut (drool alone is the sharper evidence),
and the closer "I was the one pinned under his head" lands the reversal —
the accused could not have left. An explicit "making him late" variant
was tried and rejected: it sacrificed the quotable "hostage situation
'oversleeping'" twist, and oversleeping already states the lateness.

Final line (131 of 160 characters):
"Objection: he drooled on me for eight hours, then called our hostage
situation 'oversleeping'. I was the one pinned under his head."
"""

import os

LINE = (
    "Objection: he drooled on me for eight hours, then called our "
    "hostage situation 'oversleeping'. I was the one pinned under his head."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap {MAX_CHARS}"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
