#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt.

The joke: the human's whole career, hours and money are judged by
the only metric a cat respects -- the food bowl. He works twelve
hours a day to buy food the cat refuses to eat, and the cat files
its verdict like a disappointed customer: two stars, would not
re-adopt.

Joke mechanism: the first two clauses set up the human's sacrifice
(the career, the hours, the money), and the closing review-format
verdict ("Two stars. Would not re-adopt.") reframes the whole
sentence as a customer review -- the laugh lands on the last words,
where the sentence chooses to stop.
"""

import os

LINE = (
    "He works twelve hours a day to buy the food I refuse to eat, "
    "then wonders why I stare at him like he's the disappointment. "
    "Two stars. Would not re-adopt."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
