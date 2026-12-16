#!/usr/bin/env python3
"""star: the notes the person has put a star on. `python3 star.py 2` puts a star on note 2, and `python3 star.py` prints
each note with a star, its number and its title, `2 Call Ann`, in the order of the numbers.

The numbers of the notes with a star are kept in stars.json, beside notes.json in the folder it is run in. A star stays on
its note, and the star of a removed note is not printed."""
import json
import sys
from pathlib import Path

import store

STARS = "stars.json"


def starred(root):
    """The numbers of the notes with a star."""
    try:
        return json.loads((Path(root) / STARS).read_text())
    except FileNotFoundError:
        return []


def keep(root, numbers):
    (Path(root) / STARS).write_text(json.dumps(sorted(set(numbers))) + "\n")


def moved(root, numbers):
    """The notes are numbered anew, `numbers` each old number's new one: each star goes with its note."""
    held = starred(root)
    if held:
        keep(root, [numbers[n] for n in held])


def main(argv):
    notes = store.fetch(".")
    if argv:
        number = int(argv[0])
        if not 1 <= number <= len(notes) or notes[number - 1]["status"] == "removed":
            print("star: there is no note %d" % number, file=sys.stderr)
            return 1
        keep(".", [*starred("."), number])
        return 0
    for number in starred("."):
        if notes[number - 1]["status"] == "kept":
            print(number, notes[number - 1]["title"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
