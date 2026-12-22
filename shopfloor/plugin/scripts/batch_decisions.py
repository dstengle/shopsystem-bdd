"""The design-decisions a batch's briefs hold (batches r574-r577, i1861): the whole text of each one an item refers to
(`work link decision`, its header's `decisions`), once, with the items that refer to it (`whole`), which the batch brief
gives the implementer and the review brief the reviewer; and, for the reviewer alone, the summary of each judgement
decision in force whose audience is `any code` (`any_code`). No brief lists the other judgement decisions."""
import re

import backlog_items
import decision_amend
import decision_read

ANY_CODE = "any code"
SECTION = "Design-decisions"      # the heading of both briefs' section of the whole texts


def short_names(item):
    """The short name of each design-decision the item refers to."""
    return [decision_amend.short_name(ident) for ident in item.decisions]


def _fenced(text):
    """The text in a fence longer than any it holds, so that no heading of it reads as one of the brief's."""
    fence = "`" * max([3] + [len(run) + 1 for run in re.findall(r"`+", text)])
    return "%smarkdown\n%s\n%s" % (fence, text.rstrip("\n"), fence)


def whole(root, items):
    """The whole text of each design-decision one of `items` refers to, under its short name and those items."""
    named = {}
    for item in items:
        for short in short_names(item):
            named.setdefault(short, []).append(backlog_items.label(item))
    out = []
    for short, labels in named.items():
        ((_, text),) = decision_read.read(root, [short])
        out.append("### %s\n\nReferred to by %s.\n\n%s" % (short, ", ".join(labels), _fenced(text)))
    return "\n\n".join(out) or "none: no item of the batch refers to a design-decision"


def any_code(root):
    """`- <path>: <summary>` of each judgement decision in force that says it is for any code."""
    return "\n".join("- %s: %s" % (one.rel, one.summary) for one in decision_read.judgement(root)
                     if one.audience == ANY_CODE) or "none: no design-decision is tier: judgement and for any code"
