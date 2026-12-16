"""`spec show feature <product feature>` (product.show feature, i1617, product r109, r110): a product feature shown with
every item of the backlog placed under it (`feature:`, `work feature`), each with its status, and its progress, the
number of those items and the number of them delivered (decision 0209: read off the items, never set by hand; an item
in an open batch is not delivered); a product feature the product does not hold refused naming it. It writes nothing.
`spec show work`, the work structure, is spec_work_structure's, under the same `show`."""
import json

import backlog_items
import product_store
import spec_work_structure
from plumbing.shop_refused import Refused


def show(root, feature):
    """The product feature `feature` with the items placed under it, each `{id, title, status}`, and its progress."""
    if feature not in product_store.read(root).get("features", {}):
        raise Refused("{names} %s is no product feature of the product: spec feature declares one" % feature,
                      reason="product feature outside the product", names=["parameter:product feature"])
    placed = [{"id": i.name, "title": i.title, "status": i.status}
              for i in backlog_items.items(root) if i.feature == feature]
    return {"product feature": feature, "items": placed, "count": len(placed),
            "delivered": sum(1 for i in placed if i["status"] == "delivered")}


def lines(shown):
    """What `spec show feature` prints: the feature and its progress, then each item with its status."""
    out = ["product feature %s: %d of %d items delivered" % (shown["product feature"], shown["delivered"],
                                                              shown["count"])]
    out += ['  %s %s "%s"' % (i["id"], i["status"], i["title"]) for i in shown["items"]]
    return out


def cmd_show(args):
    if args.what == "work":
        return spec_work_structure.cmd(args)
    shown = show(args.root, args.product_feature)
    print(json.dumps(shown, indent=2) if args.json else "\n".join(lines(shown)))
    return 0


def add_parsers(sub):
    s = sub.add_parser("show", help="show a part of the product")
    what = s.add_subparsers(dest="what", required=True)
    f = what.add_parser("feature", help="a product feature with the items placed under it, each with its status, and "
                                        "its progress, the delivered items of all")
    f.add_argument("product_feature", metavar="product feature", help="the product feature's id")
    f.add_argument("--json", action="store_true", help="print it as JSON")
    spec_work_structure.add_parser(what)


COMMANDS = {"show": cmd_show}
