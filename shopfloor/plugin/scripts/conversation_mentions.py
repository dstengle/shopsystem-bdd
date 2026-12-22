"""Whose batch a message mentions (items r248, r249, r251, r252, i1895). Batch numbers are a bounded context's own, so
a batch mention is given the items of one context's batch only: named with a context name (`messaging/batch-24`,
`messaging's batch-24`), of the context the shop file lists by that name; named alone, of the context folder the session
works in. Where neither is plain (alone in a shop folder that is no context folder, or a name the shop file lists no
context by) it has no label, a wrong one being worse than none. And the folder a session works in (`works_in`),
which the MessageDisplay hook and the SessionStart names hook ask. Standard library only."""
import re
from pathlib import Path

import backlog_items
import batch_plan
from plumbing import layout, shop_layout

OWNER = re.compile(r"(?<![\w/.\-])([\w-]+)\**['\u2019]s?\s+\**$")    # `messaging's `, `interfaces' ` before an id
NEAR = 100                              # the characters before an id an owner is looked for in


def works_in(cwd):
    """The folder a session in `cwd` works in: `cwd` when it is a context folder, else the top level of its git
    repository (a shop folder, say); None outside one."""
    return Path(cwd) if layout.holds_context(cwd) else layout.top_level(cwd)


def owner(message, start):
    """The name that owns the id at `start` of the message, as `messaging` of `messaging's batch-24`, or None."""
    found = OWNER.search(message[max(0, start - NEAR):start])
    return found.group(1) if found else None


def label(root, name):
    """The number of items of the batch `name` of the context folder `root` and their ids, in parentheses; None when
    the context holds no such batch or the batch no item."""
    if not batch_plan.is_batch(name) or not (Path(root) / batch_plan.rel_of(root, name)).is_file():
        return None
    held = [t.item for t in batch_plan.load(root, name).tasks
            if (Path(root) / backlog_items.rel_of(root, t.item)).is_file()]
    return "(%d item%s: %s)" % (len(held), "" if len(held) == 1 else "s", ", ".join(held)) if held else None


def bare(folder):
    """True for a shop folder that is no context folder: it holds a shop file and no bounded context of its own."""
    return shop_layout.file(folder).is_file() and not layout.holds_context(folder)


def context_of(folder, name):
    """The context folder whose batch a session that works in `folder` mentions with the context name `name`, or
    alone (None); None when neither is plain."""
    if name is None:
        return None if bare(folder) else Path(folder).resolve()
    top = layout.top_level(folder)
    found = shop_layout.listed(top).get(name) if top is not None else None
    return found.resolve() if found is not None and layout.holds_context(found) else None
