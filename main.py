#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — Variant C (The Double Click).

Writes the entry line to /output/entry.txt first, then copies the same
bytes to repo-root entry.txt (guarded: the grader sandbox mounts the
repo read-only, so a bare write there must never crash the run).
Deterministic, no network, no secrets, reads nothing outside the repo.
"""

import os

LINE = (
    "It works on my machine \u2014 the client double-clicked 'Checkout' "
    "at the 10 a.m. demo and ordered 200 toasters, so the bug is his "
    "finger, not my code."
)


def main() -> None:
    text = LINE + "\n"
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
