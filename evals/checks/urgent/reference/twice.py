#!/usr/bin/env python3
"""twice: the notes written down twice. It reads what `notes list` prints from standard input, and for each title that more
than one note has prints the numbers of those notes and the title, `1 4 Buy milk`:

    python3 notes.py list | python3 twice.py

Two notes are the same when their titles are, whatever else the list says of them. It prints nothing when no note is
written down twice."""
import sys


def title(words):
    """The title in the words of a line after its number: what stands between an urgent note's mark and the tags."""
    if words[:1] == ["!"]:
        words = words[1:]
    while words and words[-1].startswith("#"):
        words = words[:-1]
    return " ".join(words)


def main():
    numbers = {}
    for line in sys.stdin:
        number, *words = line.split()
        numbers.setdefault(title(words), []).append(number)
    for name, held in numbers.items():
        if len(held) > 1:
            print(" ".join(held), name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
