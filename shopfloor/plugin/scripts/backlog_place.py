"""`work place --item b<n> --capability <name>` (backlog.place, b1214): an open item put in the capability it belongs
to, the part of the product it is for, its file then saying `capability: <name>`, one commit of that file (items
r122); a capability with no capability file refused, naming it (r123), and a closed item refused, naming it (r124),
both said when both hold, nothing written. `work feature <item> --under <product feature>` (backlog.place feature,
i1611): an item placed under the one product feature its work moves forward, its file then saying `feature: <id>`, one
commit of that file (items r139, r141); a product feature the product file does not hold refused, naming it (r140)."""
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


def under(root, name, feature):
    """The item `name` placed under the product feature `feature` it moves forward, in place of any it moved forward
    before; a product feature the product does not hold refused naming it (items r139-r141)."""
    import product_store
    item = find(root, name)
    if feature not in product_store.read(root).get("features", {}):
        raise Refused("work feature: {names} %s is no product feature of the product: spec feature declares one"
                      % feature, reason="product feature outside the product", names=["product feature:%s" % feature])
    if item.feature == feature:
        return item
    item.feature = feature
    commit(root, item, "work feature: %s under %s" % (label(item), feature))
    return item


def add_parsers(sub):
    p = sub.add_parser("place", help="put an item that is not delivered, refused or withdrawn in the capability it "
                                     "belongs to, the part of the product it is for")
    p.add_argument("--item", required=True, help="the item, b<n>")
    p.add_argument("--capability", required=True, help="the capability, the name of its file under the spec's "
                                                       "capabilities")
    p = sub.add_parser("feature", help="place an item under the product feature its work moves forward")
    p.add_argument("item", help="the item, i<n>")
    p.add_argument("--under", dest="product_feature", required=True, help="the product feature's id")


def cmd_place(args):
    item = place(args.root, args.item, args.capability)
    print("%s belongs to %s" % (label(item), item.capability))
    return 0


def cmd_feature(args):
    item = under(args.root, args.item, args.product_feature)
    print("%s moves forward %s" % (label(item), item.feature))
    return 0


COMMANDS = {"place": cmd_place, "feature": cmd_feature}
