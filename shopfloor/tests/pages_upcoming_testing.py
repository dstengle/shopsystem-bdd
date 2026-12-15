"""The epics of the work page's Up next (i1624), for pages_handlers_work_upcoming: `write(root)` writes, beside the shop
of pages_work_testing, a started epic and a draft one holding items of several statuses and product features, and items
of no epic that move the same features forward. `features()`, `to_deliver()` and `unfeatured()` say what the page is to
give of the started epic: the draft one it does not give at all."""
import json

import pages_batch_testing as B
import pages_testing as P
from plumbing import layout

STARTED, DRAFT = "epic-20", "epic-21"
# {an epic: (its status, {an item it holds: (its status, the product feature it moves forward or None)})}
EPICS = {STARTED: ("started", {"i50": ("ready", "stir-soup"), "i51": ("delivered", "stir-soup"),
                               "i52": ("shaped", None), "i53": ("withdrawn", None), "i54": ("refused", "keep-food"),
                               "i55": ("in-batch", "keep-food"), "i56": ("idea", None)}),
         DRAFT: ("draft", {"i57": ("ready", "sweep-floor")})}
OTHERS = {"i58": ("delivered", "stir-soup"), "i59": ("in-batch", "stir-soup"), "i60": ("ready", "stir-soup"),
          "i61": ("delivered", "sweep-floor")}
LEFT_OUT = ("delivered", "refused", "withdrawn")
# {each product feature declared: (the jobs it serves, its use case names, its query names)}, for its page (i1626)
FEATURES = {"stir-soup": (["stir-soup", "keep-food"], ["Stir the soup", "Taste <the> soup"], ["Soup & stirred"]),
            "keep-food": (["keep-food"], ["Keep the food"], []), "sweep-floor": ([], [], ["Floor swept"])}
# the started epic of pages_testing's shop: its items still to deliver, none of which moves a product feature forward
BASE = {"epic-6": ["b3"]}


def every():
    """{each item written: (its status, its product feature or None)}."""
    return {**OTHERS, **{name: each for _, held in EPICS.values() for name, each in held.items()}}


def held():
    return EPICS[STARTED][1]


def features():
    """{each product feature an item of the started epic moves forward: (how many items move it forward, how many of
    them are delivered, how many are in a batch)}."""
    out = {}
    for feature in dict.fromkeys(f for _, f in held().values() if f):
        its = [status for status, f in every().values() if f == feature]
        out[feature] = (len(its), its.count("delivered"), its.count("in-batch"))
    return out


def to_deliver():
    """{each product feature of features(): the items of the started epic still to deliver that move it forward}."""
    return {feature: [n for n, (status, f) in held().items() if f == feature and status not in LEFT_OUT]
            for feature in features()}


def unfeatured():
    """The items of the started epic still to deliver that move no product feature forward."""
    return [n for n, (status, f) in held().items() if f is None and status not in LEFT_OUT]


def write(root):
    """The epics and the items written in the context folder `root`, and the product features they move forward
    declared in its product file."""
    lay = layout.default(root)
    for name, (status, feature) in every().items():
        B.item(root, name, status, feature, [])
    for name, (status, items) in EPICS.items():
        P._file(lay.epics / ("%s.md" % name.partition("-")[2]), "epic", name,
                (("status", status), ("quotes", "[quote-5]"), ("items", "[%s]" % ", ".join(items))),
                "# The <%s> epic\n\n## Goal\n\nA goal.\n" % status)
    declared = dict.fromkeys(f for _, f in every().values() if f)      # the product holds each, for its page
    with lay.product.open("a", encoding="utf-8") as product:
        product.write("".join('\n[features."%s"]\nserves = %s\nuse_cases = %s\nqueries = %s\n' % (
            feature, *(json.dumps(names) for names in FEATURES[feature])) for feature in declared))
