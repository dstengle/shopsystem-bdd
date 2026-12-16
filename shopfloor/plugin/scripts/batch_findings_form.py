"""The findings form (capability pr-review r8, D9): the sections, findings and earlier findings' statuses of a findings
file or of a review's record, read with a slip taker, called with each way the text departs from the form.

A record's is `strict`: the first slip is refused, naming the record. A reply's is a `Slips`, which keeps every slip
in the order it is read and refuses them all at once (`refuse`) with the `reply outside the findings form` reason, so
that the reviewer mends them in one turn (review-guarantees r19, i1494): the refusal names the reply (`file:<path>`),
each slip (`slip:<text>`) and, beside them, what a slip is of (`review finding:<title>`, r21, `place:<place>`, r20)."""
import re
from dataclasses import dataclass

import batch_finding_item
from plumbing.shop_files import Refused

GRADES = ("Critical", "Important", "Minor")
TRIAGES = ("fix now", "observation", "drop")
SECTIONS = ("Verdict", "Findings", "Earlier findings")
HEADING = re.compile(r"^### (?:(f[1-9]\d*) )?(\S+) (.+?):(?: (.*))?$")
EARLIER = re.compile(r"^- (f[1-9]\d*): (fixed(?:[.,;:]?(?:\s+\S.*)?)|not fixed: \S.*)$")
NAMES_EARLIER = re.compile(r"^\W*(f[1-9]\d*)\b")       # a line out of the form that still answers an earlier finding
OUTSIDE = "reply outside the findings form"     # reviews.conclude's refusal reason (review-guarantees r19-r21)


@dataclass
class Finding:
    fid: str | None
    grade: str
    triage: str
    title: str
    item: str | None
    where: str | None
    body: str


def strict(rel):
    """The slip taker of the record `rel`: its first slip refused, naming it."""
    def slip(text, *_names):
        raise Refused("%s: %s" % (rel, text))
    return slip


class Slips:
    """The slip taker of a reply: every slip in it, in order, each once, with what its refusal names beside them."""

    def __init__(self):
        self.said, self.names = [], []

    def __call__(self, text, *names):
        self.said += [] if text in self.said else [text]
        self.names += [n for n in names if n not in self.names]

    def refuse(self, rel):
        """The reply `rel` refused with every slip in it; nothing where it has none."""
        if not self.said:
            return
        listed = self.said[0] if len(self.said) == 1 else "%d slips:%s" % (
            len(self.said), "".join("\n- %s" % s for s in self.said))
        raise Refused("%s: %s: %s" % (rel, OUTSIDE, listed), reason=OUTSIDE,
                      names=["file:%s" % rel] + ["slip:%s" % s for s in self.said] + self.names)


def _fenced(lines):
    """(line, whether it is text in a fenced block) of each line; a fence's own lines are text too (review S2)."""
    fence = None
    for line in lines:
        mark = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence is None and mark:
            fence = mark.group(1)
            yield line, True
        elif fence is not None:
            if mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence) and \
                    not line.strip()[len(mark.group(1)):].strip():
                fence = None
            yield line, True
        else:
            yield line, False


def sections(text, slip):
    """{heading: its text} of each `## ` section."""
    found, heading, early = {}, None, False
    for line, fenced in _fenced(text.split("\n")):
        if line.startswith("## ") and not fenced:
            heading = line[3:].strip()
            if heading not in SECTIONS:
                slip("## %s is not a section of a findings file (%s)" % (
                    heading, ", ".join("## %s" % s for s in SECTIONS)))
            if heading in found:
                slip("## %s is there twice" % heading)
            found.setdefault(heading, [])
        elif heading is not None:
            found[heading].append(line)
        elif line.strip() and not line.startswith("# ") and not early:
            early = True       # the text before the first section is one slip, however many lines it has
            slip("a line before the first `## ` section: %s" % line)
    return {h: "\n".join(b).strip("\n") for h, b in found.items()}


def _value(rest, key, heading, slip):
    """The value of the finding's next line, taken off `rest` when it is its `- <key>:` line, well formed or not."""
    line = rest[0] if rest else ""
    if line.startswith("- %s: " % key):
        value = rest.pop(0)[len("- %s: " % key):].strip()
        return None if value in ("", "-") else value
    if re.match(r"[\s*-]*%s[\s*]*:" % key, line, re.IGNORECASE):
        rest.pop(0)
    slip("%s: the line %r is not `- %s: <value>` (or `- %s: -`)" % (heading, line, key, key))
    return None


def _heading(line, numbered, slip):
    """(fid, grade, triage, title) of a finding's heading, None for each part it does not give."""
    m = HEADING.match(line)
    if not m or bool(m.group(1)) != numbered:
        slip("the heading %r is not `### %s<grade> <triage>: <title>`" % (line, "f<m> " if numbered else ""))
        return None, None, None, line[len("### "):].strip()
    fid, grade, triage, title = m.groups()
    if grade not in GRADES:
        slip("%s: the grade %r is not one of %s" % (line, grade, ", ".join(GRADES)))
    if triage not in TRIAGES:
        slip("%s: the triage %r is not one of %s" % (line, triage, ", ".join(TRIAGES)))
    if not (title or "").strip():
        slip("%s: the finding has no title" % line)
    return fid, grade, triage, (title or "").strip()


def findings(text, slip, numbered):
    """Each `Finding` of the `## Findings` section `text`, numbered (a record's) or not (a reply's)."""
    if text.strip() == "None.":
        return []
    found, stray = [], False
    for line, fenced in _fenced(text.split("\n")):
        if line.startswith("### ") and not fenced:
            found.append((line, _heading(line, numbered, slip), []))
        elif found:
            found[-1][2].append(line)
        elif line.strip() and not stray:
            stray = True
            slip("## Findings: a line that is not under a `### ` heading: %s (`None.` alone when there are none)"
                 % line)
    out = []
    for line, (fid, grade, triage, title), rest in found:
        while rest and not rest[0].strip():
            rest.pop(0)
        item = batch_finding_item.item_of(_value(rest, "item", line, slip), slip)
        where = _value(rest, "where", line, slip)
        body = "\n".join(rest).strip("\n")
        if triage == "fix now" and not body.strip():
            slip("%s: a fix now finding has no text after its `- where:` line: say what is wrong, why it matters and "
                 "the fix" % line)
        out.append(Finding(fid, grade, triage, title, item, where, body))
    return out


def reply(text, slip):
    """(verdict, findings, earlier) of a reply read in the findings form alone, with no batch to check it against:
    its sections, its verdict, its findings and its earlier findings' statuses (review-guarantees r19, r23)."""
    found = sections(text, slip)
    verdict = found.get("Verdict", "").strip()
    if not verdict:
        slip("## Verdict is missing or empty")
    if "Findings" not in found:
        slip("## Findings is missing (write `None.` under it when there are none)")
    return (verdict, findings(found.get("Findings", "None."), slip, numbered=False),
            earlier(found.get("Earlier findings", ""), slip))


def earlier(text, slip):
    """{f<m>: its status, as said} of the `## Earlier findings` section `text`; a finding whose line is out of the
    form answered with none, so that its line is the one slip of it."""
    said = {}
    for line in text.split("\n"):
        if not line.strip() or line.strip() == "None.":
            continue
        m = EARLIER.match(line)
        if not m:
            slip("## Earlier findings: the line %r is not `- f<m>: fixed` or `- f<m>: not fixed: <why>`, either with "
                 "a status reason after it or not" % line)
            named = NAMES_EARLIER.match(line)
            if named:
                said.setdefault(named.group(1), "")
            continue
        if said.get(m.group(1)):
            slip("## Earlier findings: %s is there twice" % m.group(1))
        said[m.group(1)] = m.group(2)
    return said
