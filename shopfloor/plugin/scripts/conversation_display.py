"""`work display` (items r103-r105, b870): a message a session displays given back with the title of each item it
mentions beside the item's id (`b861` as `b861 "The laying area is retired"`) and the labels of the items of each batch
it mentions beside the batch's id (`batch-245 (b870 "...", b880 "...")`); an id no item or batch has, an id already
followed by a title (a double quote or an opening parenthesis after it) and an id inside a longer word (a branch
`batch-245-b870`, a path `.shop/backlog/b870.md`) left as written. And the MessageDisplay hook's `work display --hook`
(conversation_hook display): the hook's stdin JSON's `delta` given back as `hookSpecificOutput.displayContent`,
nothing printed when it is unchanged or anything goes wrong, so that Claude Code shows the original. Display only:
the transcript and what Claude reads keep the message as written. Standard library only."""
import json
import re

import backlog_items
import batch_plan
from plumbing import layout, shop_layout
from plumbing.migrate_write import top_level

ID = re.compile(r"(?<![\w/.\-])([a-z]+(?:-\d+|\d+))(?![\w/\-])")
TITLED = re.compile(r"\s?[\"“(]")       # what follows an id already given its title


def labels(root):
    """{id: what follows it}: each item's quoted title, each batch's labels of its tasks' items in parentheses."""
    items = {i.name: i for i in backlog_items.items(root)}
    found = {name: '"%s"' % item.title for name, item in items.items()}
    for batch in batch_plan.batches(root):
        held = [backlog_items.label(items[t.item]) for t in batch.tasks if t.item in items]
        if held:
            found[batch.name] = "(%s)" % ", ".join(held)
    return found


def display(root, message):
    """The message with each id an item or a batch has given its title (labels), every other word as written."""
    if not ID.search(message):
        return message
    known = labels(root)

    def named(match):
        ident = match.group(1)
        if ident not in known or TITLED.match(message, match.end()):
            return ident
        return "%s %s" % (ident, known[ident])
    return ID.sub(named, message)


def context(cwd):
    """The context folder a session in `cwd` displays for, a shop folder's record context's; None without `.shop/`."""
    root = top_level(cwd)
    root = shop_layout.recorded(root) if root is not None else None
    return root if root is not None and layout.located(root).shop.is_dir() else None


def hook_text(cwd, stdin):
    """What the MessageDisplay hook prints for its stdin JSON: the hook's answer with the delta displayed, or nothing
    when nothing changed, there is no `.shop/` or anything goes wrong (a hook never fails a message)."""
    try:
        delta = json.loads(stdin).get("delta")
        if isinstance(delta, list):
            delta = "\n".join(delta)
        root = context(cwd) if isinstance(delta, str) else None
        shown = display(root, delta) if root is not None else delta
        if root is None or shown == delta:
            return ""
        return json.dumps({"hookSpecificOutput": {"hookEventName": "MessageDisplay", "displayContent": shown}})
    except Exception:  # noqa: BLE001  (a hook never fails a message)
        return ""
