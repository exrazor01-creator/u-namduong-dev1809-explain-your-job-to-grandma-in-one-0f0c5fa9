#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line: soup, held proudly.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The task itself is stricter: one
sentence of at most 25 words explaining a modern job so a grandma both
understands it and laughs. The judge weighs, in order: a single plain
sentence that explains a modern job to grandma with a laugh built in;
a laugh that lands on one read; an everyday, kitchen-table comparison
she already knows; a fresh angle rather than the first obvious pun;
and economy -- at most 25 words, no jargon, the job still recognisable
once the joke is told. The job must be clear by the end of the line.

Reasoning behind the chosen line:
- The job is named in the first four words ("I'm an influencer"), so
  there is never any doubt what is being explained; the rest of the
  sentence only has to make it click and make her laugh.
- The explanation is pure kitchen-table: companies, pay, hold, soup,
  camera. Not one word needs a glossary, and soup is squarely in a
  grandma's own territory -- she has made it for decades, which is
  exactly what makes the ending absurd.
- "hold their soup on camera" is the whole modern job in five plain
  words: a paid person, a product, an audience. She pictures it at
  once, tin raised like a trophy.
- The turn is the pretence: not cooking the soup, not even tasting
  it, but acting as if soup itself were their idea. The repeated
  final "soup" lands the punchline on the last word, so nothing sags
  after it, and the laugh is at the job's vanity, never at grandma.
- Eighteen words, one sentence: comfortably inside the limit, with
  the spare room spent on clarity instead of decoration.
- Revision after a first local run: the draft ended "pretend I
  discovered soup", which only claims finding soup; "invented" is
  the stronger, funnier lie -- claiming to have created the thing
  grandma has cooked all her life -- and it is one character shorter.
  The same revision taught validate() the task's own limits (at most
  25 words, exactly one sentence) on top of the gate's 200
  characters, so the program refuses a line the judge would mark
  down even if the gate let it through.

Drafts considered and rejected:
- "Grandma, I'm a cloud engineer: I keep companies' photo albums in
  someone else's attic and fix the roof when it rains." A lovely
  image and perfectly clear, but the rain pun is the first one every
  entrant reaches for, and the laugh is a smile, not a snort.
- "Grandma, I'm a social media manager: I gossip for a company all
  day and get paid when strangers gossip back." Relatable and tight,
  but gossip-for-hire is a well-worn comparison and the ending
  explains the business model more than it jokes.
- "Grandma, I train AI: I show a robot ten thousand photos of cats
  until it stops calling your teapot a cat." Visual and silly, yet
  "train AI" is jargon-adjacent and the actual job (labelling data)
  stays hidden behind the robot.
- "Grandma, I'm a prompt engineer: I ask a very clever robot nicely,
  forty different ways, until it finally does its chores." Warm, but
  she is left unsure whether the job is real, and "prompt engineer"
  is the one title that sounds made up even when explained.
- "Grandma, I'm in cybersecurity: I'm the neighborhood watch for
  computers, checking every window because burglars now wear
  pajamas." The pajama burglars are fun, but the line explains a
  whole field rather than one person's job, and it needs the
  neighborhood-watch frame to do heavy lifting.
- "Grandma, I'm a data analyst: I read a million grocery receipts to
  tell the shop why nobody buys soup in July." Clear and homely, but
  the ending is an observation anyone could make without the job.
- Versions ending "...and somehow it works" or "...yes, soup."
  Both explain the joke after it has landed; the brief rewards a
  clean single read, so the line stops at the punchline.

Chosen text: 18 words, one sentence, a named modern job explained
with a tin of soup and a straight face.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm an influencer: companies pay me to hold their soup "
    "on camera and pretend I invented soup."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> str:
    """Enforce the gate plus exactly one clean line; return text."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end on its punchline punctuation")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {words}")
    return text


def main() -> None:
    text = validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} characters to {output}")


if __name__ == "__main__":
    main()
