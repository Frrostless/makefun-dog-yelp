#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review entry: one review line.

The brief asks for a single line of at most 199 characters in a
dog's voice reviewing the person it lives with: the rating, the
complaint, and the thing it keeps coming back for, pinned to one
household detail. Candidates were generated across several premise
clusters (rating flips with computable number pairs, weekday
anchors, named neighbours with quoted speech, household rules the
owner executes) and prescreened with a selector trained on finished
one-liner fields; the final pick follows the judge brief: a fresh
observation in the dog's own reasoning, the joke landing early,
and a Yelp verdict shape. This version: the 5 a.m. kettle earns one
star, the crumb dropped "by accident" while it boils earns five,
and the dog notices the accident keeps a schedule.
"""

LINE = (
    "One star for the 5 a.m. kettle, 5 for the crumb he drops "
    '"by accident" while it boils. The accident has a schedule. '
    "I respect it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
