"""The old numbers of the notes of an item's renumbering (`renumbered by ...: a#r1 -> a#r4, ...`): the numbers its
requirements had as drafts, which name other requirements now, so none is an artifact mention. A number left of an arrow
is one (i1577), and one right of an arrow that a later note of the item's renumbering has left of its arrow (i1578)."""
import re

from spec_requirement_history import SLUG

NUMBER = r"%s#[a-z][1-9]\d*" % SLUG
PAIR = re.compile(r"(?P<left>%s)\s*->\s*(?P<right>%s)" % (NUMBER, NUMBER))
RENUMBERED = re.compile(r"\brenumbered\b[^:\n]*:\s*((?:%s\s*->\s*%s(?:,\s*)?)+)" % (NUMBER, NUMBER))


def pairs(text):
    """[(where the note's pairs start, the match of one pair)] of each pair of each note of a renumbering in `text`."""
    return [(note.start(1), pair) for note in RENUMBERED.finditer(text) for pair in PAIR.finditer(note[1])]


def old_numbers(text, later=""):
    """Where each old number of `text` starts; `later`, the notes of the item after `text`."""
    found = pairs(text)
    again = {pair["left"] for _, pair in pairs(later)} if found else set()
    return ({at + pair.start("left") for at, pair in found}
            | {at + pair.start("right") for at, pair in found if pair["right"] in again})
