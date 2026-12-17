#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, rebuilt from scratch.

Brief: a single English line of 1-160 characters, spoken by a pillow
defending itself for making its owner late. Pairwise judging rewards, in
effect: a clear defence, an unexpected punchline, a voice only a pillow
could have, instant clarity, and one crisp joke with no padding.

Workshop (six text turns, fresh candidates; stock material penalised)
----------------------------------------------------------------------
Turn 1 - angles, and what to avoid. Promising territory: physical
incapacity (a pillow cannot chase, grab, or bar a door), job-description
logic (softness is the product, not a plot), the alarm as the only other
witness, and the owner's repeated voluntary return. Penalised on sight:
"five more minutes", "just resting my eyes" as the whole joke, bare
cold-side / memory-foam puns, drool-as-evidence, and any line where the
pillow is scenery rather than the accused arguing its own case.

Turn 2 - candidates 1-5, scored humor/originality/voice/clarity (/10):
 1. "I have no arms, no legs, and one job: staying flat. How exactly
    did I detain a grown adult with a snooze button?"       9/8/9/10
 2. "He put the alarm across the room, then used me as his reason not
    to cross it. I am furniture, not a getaway car."        8/8/7/9
 3. "Your Honor, my whole body is a suggestion. He chose to take it
    for three extra hours."                                  8/9/7/8
 4. "I moved nowhere and said nothing all night. A flawless alibi,
    for something stuffed with feathers."                    7/8/8/7
 5. "The label says 'support'. He cannot act betrayed that I supported
    his worst decision until 9:40."                          7/6/8/8

Turn 3 - candidates 6-10:
 6. "I am literally soft. The only force I have ever applied is a dent
    where his head used to be."                              7/8/8/8
 7. "He bought me for deep sleep, received deep sleep, and now wants
    a refund paid in punctuality."                           8/8/6/9
 8. "The alarm clock did its job at seven. He promoted me to manager
    and sent it home."                                       7/7/6/8
 9. "I kept his neck at a sensible angle while he ignored four alarms.
    That is care work, not kidnapping."                      7/7/8/8
10. "Blame the man who hears 'wake up' as an opening offer and then
    negotiates against himself."                            7/7/5/8

Turn 4 - candidates 11-15, stock check applied again:
11. "I am a pillow, not a parole officer. Keeping him vertical was
    never in my job description."                            8/6/8/9
12. "He fluffed me, flipped me, and face-planted back in. At some
    point that stops being sleep and becomes commitment."   7/7/7/8
13. "My defence is geography: I have been in this exact spot since
    Tuesday. He is the one who kept returning."              8/8/7/8
14. "He whispered 'just resting my eyes' to me, of all witnesses. I
    knew. He knew I knew. He stayed anyway."   (stock opener) 6/5/7/8
15. "If I wanted him late I would hide his keys. Instead I lay there
    being rectangular, as designed."                         7/7/8/7

Turn 5 - pairwise play-off of the four finalists (1, 3, 7, 13).
#7 is clean but the pillow could be any sleep product; #13 has a nice
geography twist yet never quite says "late". #3's "suggestion" is the
prettiest image, but it asks the judge to infer the crime. #1 beats each
of them head-to-head: it is unmistakably a defence, the anatomy list is
a voice no blanket or alarm could borrow, "detain" reframes lateness as
an impossible arrest, and the snooze button puts the owner's own hand
back in the frame - all in one breath, with no second joke trailing it.

Turn 6 - revision of the winner. An earlier draft ended "...detain a
grown adult who owns a snooze button?"; "with a snooze button" is
shorter and lands the owner's complicity harder. "Staying flat" beat
"being flat" (it sounds like diligent work, which is the pillow's whole
tone). No courtroom opener: the deadpan inventory is funnier unadorned.

Final line (112 of 160 characters):
"I have no arms, no legs, and one job: staying flat. How exactly did I
detain a grown adult with a snooze button?"
"""

import os

LINE = (
    "I have no arms, no legs, and one job: staying flat. "
    "How exactly did I detain a grown adult with a snooze button?"
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap {MAX_CHARS}"
    assert LINE.strip() == LINE and LINE, "line must not be blank or padded"
    assert "\n" not in LINE, "entry must be a single line"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
