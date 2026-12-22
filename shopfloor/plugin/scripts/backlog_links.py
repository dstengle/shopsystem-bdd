"""An item's links by type (items r194-r209, i1858). Its header holds each link that is the item's own: the quotes and
the design-decisions `shop work link quote` and `shop work link decision` give it, written here, beside its reports
(backlog_reports), the requests it was taken in from, the items it depends on and those it derives from. A link that
something else holds is worked out from there and never kept in the item: the items that depend on it, the item it was
merged into (its `## Withdrawn`, which `work merge` writes), its epic and its batches."""
import re

import batch_plan
import conversation_quote
import decision_amend
import epic
from backlog_items import commit, find, label
from plumbing import shop_files

FIELDS = {"quote": "quotes", "decision": "decisions"}
SAID = {"quote": "quote", "decision": "design-decision"}
PREFIX = "design-decision/"
MERGED = re.compile(r'Merged into ([ib][1-9]\d*) "')     # as backlog_note.merge writes it
WORKED_OUT = ("depended on by", "merged into", "epic", "batches")
OF_ITEMS = ("depends on", "derives from", "depended on by", "merged into")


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


def by_type(root, item, every):
    """{type: ids} of every link of the item, `every` the items of the backlog: those its header holds, then those
    worked out from what holds the item (each `work show` gives, items r205-r209)."""
    merged = MERGED.match(item.sections.get("Withdrawn") or "") if item.status == "withdrawn" else None
    held_in = epic.holding(root, item.name)
    return {"depends on": list(item.depends_on), "derives from": list(item.origins), "quotes": list(item.quotes),
            "decisions": list(item.decisions), "reports": list(item.reports), "requests": list(item.requests),
            "depended on by": [i.name for i in every if item.name in i.depends_on],
            "merged into": [merged.group(1)] if merged else [], "epic": [held_in.name] if held_in else [],
            "batches": [b.name for b in batch_plan.batches(root) if any(t.item == item.name for t in b.tasks)]}


def shown(links, every):
    """The lines `work show` prints of `by_type`'s links, an item by its label: a type the header holds always, `-`
    when there is none, one worked out only when there is one."""
    by_name = {i.name: i for i in every}

    def said(kind, ident):
        if kind not in OF_ITEMS:
            return ident
        return label(by_name[ident]) if ident in by_name else "%s (missing)" % ident
    return ["  %s: %s" % (kind, ", ".join(said(kind, i) for i in idents) or "-") for kind, idents in links.items()
            if idents or kind not in WORKED_OUT]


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
