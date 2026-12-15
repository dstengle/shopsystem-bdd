"""`work describe <item> --plain <text> --benefit <sentence>` (backlog.describe, i1621): an item given a plain title, a
few words the pages show in place of its title, and a benefit, one sentence of what it gives the person, its file then
saying `plain_title:` and `benefit:`, one commit of that file (items r147); a plain title longer than the plain title
limit refused, naming it and the limit, nothing written (r148). `work show` gives both (r149)."""
from backlog_items import (
    DESCRIBED,
    Refused,
    commit,
    find,
    label,
    one_line,
    parse,
    render,
)

LIMIT = 60      # the plain title limit: the characters a plain title may have (spec/vocabulary/tracking.md)
WHAT = {"plain_title": "plain title", "benefit": "benefit"}


def describe(root, name, plain=None, benefit=None):
    """The item `name` given the plain title and the benefit given (each in place of any before); refused when
    neither is given, a text is not one line, the plain title exceeds the limit, or a text cannot be kept as given."""
    given = {k: v for k, v in zip(DESCRIBED, (plain, benefit)) if v is not None}
    if not given:
        raise Refused("work describe: give the item a plain title (--plain), a benefit (--benefit) or both")
    given = {k: one_line(v, WHAT[k]) for k, v in given.items()}
    if len(given.get("plain_title", "")) > LIMIT:
        raise Refused('work describe: the plain title "{names}" has %d characters, over the plain title limit of %d'
                      % (len(given["plain_title"]), LIMIT), reason="plain title exceeding the plain title limit",
                      names=["plain title:%s" % given["plain_title"]])
    item = find(root, name)
    if all(getattr(item, k) == v for k, v in given.items()):
        return item
    for k, v in given.items():
        setattr(item, k, v)
    kept = parse(render(item), item.rel)
    unkept = [WHAT[k] for k, v in given.items() if getattr(kept, k) != v]
    if unkept:     # a text the item file's frontmatter cannot hold as given (a quote then ` #`)
        raise Refused("work describe: the %s cannot be kept as given; write it without a quotation mark"
                      % " and the ".join(unkept))
    commit(root, item, "work describe: %s" % label(item))
    return item


def add_parsers(sub):
    p = sub.add_parser("describe", help="give an item a plain title, a few words the pages show in place of its "
                                        "title, and a benefit, one sentence of what it gives the person")
    p.add_argument("item", help="the item, i<n>")
    p.add_argument("--plain", help="the plain title, at most %d characters" % LIMIT)
    p.add_argument("--benefit", help="one sentence of what the item gives the person")


def cmd_describe(args):
    item = describe(args.root, args.item, args.plain, args.benefit)
    print("%s is described" % label(item))
    for k in DESCRIBED:
        print("  %s: %s" % (WHAT[k], getattr(item, k) or "-"))
    return 0


COMMANDS = {"describe": cmd_describe}
