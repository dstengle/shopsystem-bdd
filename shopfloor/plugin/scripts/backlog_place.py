"""`work place --item b<n> --capability <name>` (backlog.place, b1214): an open item put in the capability it belongs
to, the part of the product it is for, its file then saying `capability: <name>`, one commit of that file (items
r122); a capability with no capability file refused, naming it (r123), and a closed item refused, naming it (r124),
both said when both hold, nothing written."""
import re

from backlog_items import CAPABILITY, Refused, commit, find, label
from plumbing import layout

OPEN = ("idea", "refined", "shaped", "ready", "in-batch", "needs-input")


def place(root, name, capability):
    """The item `name`, open, placed in the capability `capability` that exists; else refused naming what fails."""
    item, lay = find(root, name), layout.of(root)
    problems, names = [], []
    if not re.fullmatch(CAPABILITY, capability or "") or not lay.capability(capability).is_file():
        problems.append("there is no capability %s in %s/" % (capability, lay.relative(lay.capabilities)))
        names.append("capability:%s" % capability)
    if item.status not in OPEN:
        problems.append("%s is %s; an item placed in a capability is %s" % (
            label(item), item.status, ", ".join(OPEN[:-1]) + " or " + OPEN[-1]))
        names.append("item:%s" % item.name)
    if problems:
        raise Refused("work place: %s" % "; ".join(problems), names=names)
    if item.capability == capability:
        return item
    item.capability = capability
    commit(root, item, "work place: %s in %s" % (label(item), capability))
    return item


def add_parsers(sub):
    p = sub.add_parser("place", help="put an item that is not delivered, refused or withdrawn in the capability it "
                                     "belongs to, the part of the product it is for")
    p.add_argument("--item", required=True, help="the item, b<n>")
    p.add_argument("--capability", required=True, help="the capability, the name of its file under the spec's "
                                                       "capabilities")


def cmd_place(args):
    item = place(args.root, args.item, args.capability)
    print("%s belongs to %s" % (label(item), item.capability))
    return 0


COMMANDS = {"place": cmd_place}
