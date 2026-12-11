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
and a Yelp verdict shape. This version: a promised 10-minute Monday walk becomes 47 minutes
because a park bench had "good light" - a computable over-delivery
the dog rates five stars, confused.
"""

LINE = (
    "He promised a 10-minute walk on Monday and delivered 47 "
    'minutes because the park bench had "good light." Five stars, '
    "confused."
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
