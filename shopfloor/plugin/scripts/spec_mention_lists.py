"""The mention lists of a text (capability pages, i1582): words that name several quotes or design-decisions at once, a
range as `quotes 292 to 295` or a list as `decisions 0115 and 0122` (`quotes 3, 5 and 8`), each of which is an artifact
mention of its own. `listed(text)` gives a candidate (spec_pages' form) for each artifact one names: the first over the
kind's word and its number, each other over its own number, and each number inside a range none of its words write,
of no width, at the end of the range's first number. `shown(artifact)` is how a page writes a number no word writes."""
import re

KINDS = {"quotes": ("quote-%d", r"[1-9]\d*"), "decisions": ("decision %04d", r"\d{4}")}
JOINS = r"(?:\s*,\s*(?:and\s+)?|\s+(?:and|or|to)\s+|\s*[-–]\s*)"
WIDEST = 50     # the most numbers a range is read as naming; a wider one names its two ends alone


def form(word, number):
    return re.compile(r"(?<![\w#-])(?:design-)?(?P<word>%s)\s+%s(?:%s%s)+(?![\w#]|-\w)" % (
        word, number, JOINS, number), re.IGNORECASE)


FORMS = {word: form(word, number) for word, (_, number) in KINDS.items()}


def listed(text):
    """[(start, end, name, False)] of each artifact each mention list of `text` names, in order."""
    out = []
    for word, found in FORMS.items():
        name, number = KINDS[word]
        for m in found.finditer(text):
            at, before = m.end("word"), None      # the end of the number before, and its value
            for one in re.finditer(number, text[at:m.end()]):
                start, end, value = at + one.start(), at + one.end(), int(one.group())
                if before and re.search(r"\bto\b|[-–]", text[before[0]:start]) and 0 < value - before[1] <= WIDEST:
                    out += [(before[0], before[0], name % inner, False) for inner in range(before[1] + 1, value)]
                out.append((start if before else m.start(), end, name % value, False))
                before = (end, value)
    return out


def shown(artifact):
    """The number a page writes for an artifact a range names inside it: a decision's from its title, a quote's from its
    name."""
    found = re.match(r"\d+", artifact.title) if artifact.kind == "design-decision" else None
    return found.group() if found else artifact.name.rpartition("-")[2]
