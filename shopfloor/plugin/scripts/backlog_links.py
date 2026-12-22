"""An item's links by type (items r194-r209, i1858). Its header holds each link that is the item's own: the quotes and
the design-decisions `shop work link quote` and `shop work link decision` give it, written here, beside its reports
(backlog_reports), the requests it was taken in from, the items it depends on and those it derives from. A link that
something else holds is worked out from there and never kept in the item: the items that depend on it, the item it was
merged into (its `## Withdrawn`, which `work merge` writes), its epic and its batches."""
import re

import conversation_quote
import decision_amend
from backlog_items import Refused, commit, find, items, label
from plumbing import shop_files

FIELDS = {"quote": "quotes", "decision": "decisions"}
SAID = {"quote": "quote", "decision": "design-decision"}
PREFIX = "design-decision/"
MERGED = re.compile(r'Merged into ([ib][1-9]\d*) "')     # as backlog_note.merge writes it


def reference(root, kind, text):
    """The id the item's header names the quote (`quote-<n>`) or the design-decision (`design-decision/<short name>`)
    by; one that does not exist refused, naming it."""
    text = text.strip()
    if kind == "quote":
        return conversation_quote.find(root, text).name
    short = text[len(PREFIX):] if text.startswith(PREFIX) and text.count("/") == 1 else text
    _, _, data = decision_amend.found(root, short, short=True)
    return PREFIX + decision_amend.short_name(data["id"])


def link(root, name, kind, text):
    """The item naming the quote or the design-decision; one it names already is left as it is."""
    item = find(root, name)
    ident = reference(root, kind, text)
    shop_files.refuse_task_branch(root)
    held = getattr(item, FIELDS[kind])
    if ident not in held:
        setattr(item, FIELDS[kind], (*held, ident))
        commit(root, item, "work link %s: %s to %s" % (kind, label(item), ident))
    return item, ident


def unlink(root, name, kind, text):
    """The item no longer naming the quote or the design-decision; one it names is taken out by the id its header has,
    whether or not it still exists, and one it does not name leaves the item as it is."""
    item = find(root, name)
    held = getattr(item, FIELDS[kind])
    ident = next((i for i in held if text.strip() in (i, i.removeprefix(PREFIX))), None) or reference(root, kind, text)
    shop_files.refuse_task_branch(root)
    if ident in held:
        setattr(item, FIELDS[kind], tuple(i for i in held if i != ident))
        commit(root, item, "work unlink: %s from %s" % (label(item), ident))
    return item, ident


def add_parsers(what):
    """`work link`'s subcommands of a quote and a decision, on its parser."""
    for kind, named in (("quote", "quote-<n>"), ("decision", "its short name, its number or its id")):
        q = what.add_parser(kind, help="link an item to a %s: the item names it under %s:" % (SAID[kind], FIELDS[kind]))
        q.add_argument("--item", required=True, help="the item, i<n>")
        q.add_argument("--" + kind, required=True, help="the %s: %s" % (SAID[kind], named))


def cmd_link(args):
    item, ident = link(args.root, args.item, args.link, getattr(args, args.link))
    print("%s refers to the %s %s" % (label(item), SAID[args.link], ident))
    return 0


def cmd_unlink(args, kind):
    item, ident = unlink(args.root, args.item, kind, getattr(args, kind))
    print("%s no longer refers to the %s %s" % (label(item), SAID[kind], ident))
    return 0
