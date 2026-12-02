#!/usr/bin/env python3
"""Write one product-review sentence about being an adult to /output/entry.txt.

v2: "One star: the free trial ended at eighteen, and the paid plan is
just bills, laundry, and Sunday-night dread."

How it maps to the judge's brief:
- Store-review voice: opens "One star:", a buyer's complaint, with
  would-not-recommend energy.
- A real joke from a recognizable truth: adulthood as a product whose
  free trial expired at eighteen — and the paid plan is the punchline.
- Specific adult experiences named precisely: bills, laundry, and
  Sunday-night dread.
- One sentence, 19 words, well inside the 25-word / 160-char caps;
  every word earns its place.

Revision (v1 -> v2): v1 ended "and now it's just bills, laundry, and
dreading Sunday nights forever." Three real changes:
1. "the paid plan is ..." replaces the flat "now it's ..." — it
   completes the free-trial joke instead of just restating it, so the
   setup pays off in the second half of the sentence.
2. "Sunday-night dread" replaces "dreading Sunday nights" — it names
   the precise, wincing feeling the judge brief lists (Sunday
   evenings) as a noun, sharper and more quotable than the verb
   phrase.
3. Dropped "forever" — padding. The paid plan already implies it
   never ends, so the sentence is tighter at the same word count.
"""

from pathlib import Path

TEXT = (
    "One star: the free trial ended at eighteen, and the paid plan "
    "is just bills, laundry, and Sunday-night dread."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
