"""One line: the funniest excuse for skipping a meeting.

Candidate lines drafted and judged against the brief
(deadpan comedy judge, pairwise, most important first):

1. "My phone snoozed the meeting alarm on my behalf. We took a vote
   on it, and I lost 1-0."
   -> CHOSEN (revised in a fresh session after the first draft).
   REVISION: the second clause was "We've agreed it was a team
   decision, and I lost the vote." That wording explains the joke
   instead of landing it -- "team decision" is abstract and the vote
   is only implied. The new clause makes the vote concrete and
   absurd: a two-voter election, phone vs. me, final score 1-0.
   "1-0" is a sharper, tighter punchline that keeps the same joke
   structure (my own phone outvoted me) while cutting 15 characters
   and giving the judge a specific detail to laugh at. It IS an
   excuse for skipping a meeting (the alarm was snoozed, so I
   missed it); it sounds like something a real person would actually
   say (phones snoozing alarms is a true, specific detail); the
   wording is fresh (no traffic, no dog, no "I was sick"); and it
   is tight -- two short sentences, no setup wasted.

2. "My password manager forgot my password, locked me out of the meeting,
   and then emailed me a reminder to attend it."
   -> Good inversion (the password manager forgetting), but it needs two
   beats and runs longer; the punchline is split across the sentence.

3. "I showed up -- to last Tuesday's meeting. I'm still sitting there if
   anyone wants to check."
   -> Funny twist, but "wrong meeting" is a familiar trope, and the
   second sentence explains the joke instead of landing it.

4. "I attended the meeting in my sleep. My calendar moved it to my
   dreams, and we still agreed on nothing."
   -> Decent, but "we agreed on nothing" is a meeting joke, not an
   excuse joke; the excuse itself is thin.

5. "My smart speaker accepted the invite, then booked me a nap instead.
   It knows me better than I do."
   -> Absurd and specific, but "knows me better than I do" is a heard-
   before closer.

6. "I was in the meeting the whole time -- muted, camera off, in a
   different time zone, and technically asleep."
   -> A list joke; funny, but it reads as a bit, not as something a
   person would actually say to get out of a meeting.

7. "I joined from the shower, so technically I was there -- you just
   couldn't see me through the steam or the shame."
   -> The steam/shame rhyme is cute, but the excuse (joining from the
   shower) is really "I was late", not "I skipped it".

8. "The meeting link expired before I did. I clicked it at 9:59 and it
   just laughed at me."
   -> The 9:59 detail is nice, but the punchline ("it laughed at me")
   is a shrug rather than a turn.

All lines are original, written for this entry; none copies any house
text or any line the alt account submitted to an earlier excuse bounty.
"""

ENTRY_LINE = (
    "My phone snoozed the meeting alarm on my behalf. "
    "We took a vote on it, and I lost 1-0."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(excuse: str) -> None:
    if not (1 <= len(excuse) <= 140):
        raise ValueError(
            f"excuse must be 1-140 characters, got {len(excuse)}"
        )
    if not excuse.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")


def main() -> None:
    validate(ENTRY_LINE)
    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
