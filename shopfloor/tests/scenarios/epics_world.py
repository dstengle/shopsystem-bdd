"""The scenario repository of features/epics.feature (not a handler module, so the glob does not load it): the epics,
items, quotes and dependencies the Givens name, kept under the scenario's `epics` and written into the repository
just before `work epic` runs (`prepare`), and the epic a run kept read back.

An epic eN is `epic-N`, an item iN `bN` (with the status a Given gives it, `statuses`), a follow-up fN the item
`work epic follow-up` wrote (`follow_ups`, read from what it said) and a prerequisite pN `b(50+N)`, so a prerequisite's number is past its
dependant's and only the dependency puts it first; a quote qN is `quote-N`. An epic a Then names that no Given made
(the epic the service keeps, `e2` after a removal) is the epic the When acted on. epics_handlers.py and
epics_handlers_then.py load this module by path as `shop_epics_world`."""
import datetime
import re
import sys

import backlog_items
import conversation_quote
import conversation_read
import epic
from plumbing import layout

STATUSES = ("idea", "shaped", "ready", "in-batch", "needs-input")
PREREQUISITE = 50


def W():
    return sys.modules["shop_work_queue_world"]


def B():
    return sys.modules["shop_backlog_world"]


def mine(step):
    """Whether the step is of a scenario of the epics capability."""
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "epics"


def world(step):
    return step.context.setdefault("epics", {"epics": {}, "items": [], "quotes": [], "deps": {}, "needs": {},
                                                "values": {}, "noted": [], "statuses": {},
                                                "follow_ups": {}, "capabilities": {}})


def number(name):
    return int(re.sub(r"^\D+", "", name))


def epic_name(name):
    return "epic-%d" % number(name)


def item_name(name):
    """`i3` is `b3`; a prerequisite `p1` is `b51`."""
    return "b%d" % (number(name) + (PREREQUISITE if name.startswith("p") else 0))


def said_item(step, name):
    """The item a Then names: a follow-up fN the one the run wrote, else `item_name`'s."""
    if name.startswith("f"):
        assert name in world(step)["follow_ups"], ("no follow-up written", step.context["result"].stderr)
        return world(step)["follow_ups"][name]
    return item_name(name)


def capability_name(name):
    """A capability cN is `area-cN`, as backlog_handlers_place names it."""
    return "area-%s" % name


def quote_name(name):
    return "quote-%d" % number(name)


def title_of(name):
    return "Title %s: the release reaches every user" % name


def question_of(name):
    """The text of the question qN a Given puts on an item (epics r44, r45): under the item's `## Question`."""
    return "Question %s for the person: which release do users run first?" % name


def asked_sections(step, name):
    """The item's sections: its `## Question` with the last question a Given put on it, none when none did."""
    asked = world(step).get("asked", {}).get(name)
    return {"Question": question_of(asked[-1])} if asked else {}


def goal_of(name):
    return "Goal %s in the person's words: every user runs the new release." % name


def held(step, name):
    """The epic `name` as the Givens made it: status, title, goal, quotes, items and whether it exists."""
    return world(step)["epics"].setdefault(name, {"status": "draft", "title": None, "goal": None, "quotes": [],
                                                  "items": [], "exists": True, "rank": None})


def acted(step, name):
    """The epic file's name of the epic `name` a Then reads: a given one's, else the one the When acted on."""
    if name in world(step)["epics"] and world(step)["epics"][name]["exists"]:
        return epic_name(name)
    return world(step)["acted"]


def read(step, name):
    """The epic a Then names, read back from its file."""
    root = step.repo
    return epic.find(root, acted(step, name))


def status_of(name):
    return STATUSES[number(name) % len(STATUSES)]


def write_item(step, name, status=None):
    deps = [world(step)["deps"][d] for d in world(step)["needs"].get(name, ()) if world(step)["deps"].get(d)]
    found = backlog_items.Item(item_name(name), "item/ex.com/prod/ctx/%s" % item_name(name), "Title of %s" % name,
                               status or world(step)["statuses"].get(name) or status_of(name), "own", value=world(step)["values"].get(name), depends_on=tuple(item_name(d) for d in deps),
                               capability=world(step)["capabilities"].get(name),
                               feature=world(step).get("features", {}).get(name),
                               sections=asked_sections(step, name))
    path = layout.located(step.repo).backlog / ("%s.md" % found.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(backlog_items.render(found))


def write_quote(step, name):
    at = datetime.datetime(2026, 12, 6, 10, 0, tzinfo=datetime.UTC)
    said = conversation_read.Message("m-%s" % name, "person", at, "Words of %s: ship the release." % name)
    found = conversation_quote.Quote(quote_name(name), "quote/ex.com/prod/ctx/%s" % quote_name(name), "session-s1",
                                     said.ident, "2026-12-06", said.text, [said])
    path = layout.located(step.repo).quotes / ("%d.md" % number(name))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(conversation_quote.render(found))


def prepare(step):
    """Every item, quote and existing epic the Givens named written, the repository committed."""
    B().index(step)
    for name in world(step)["items"]:
        write_item(step, name)
    for name in world(step)["quotes"]:
        write_quote(step, name)
    for name, had in world(step)["epics"].items():
        if not had["exists"]:
            continue
        found = epic.Epic(epic_name(name), "epic/ex.com/prod/ctx/%s" % epic_name(name), had["status"],
                          title_of(had["title"] or "of " + name), goal_of(had["goal"] or "of " + name),
                          [quote_name(q) for q in had["quotes"]], [item_name(i) for i in had["items"]], had["rank"])
        path = layout.located(step.repo).epics / ("%d.md" % number(name))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(epic.render(found))
    step.context["head"] = W().init(step.repo)
    if world(step)["noted"]:
        released(step)


def released(step):
    """The release note's items delivered after the newest release tag: the repository tagged `v0.1.0` with them
    not delivered, then each written `delivered` and committed."""
    W().git(step.repo, "tag", "v0.1.0")
    for name in world(step)["noted"]:
        write_item(step, name, "delivered")
    step.context["head"] = W().init(step.repo)


def run(step, *args):
    step.context["result"] = step.run("work", "epic", *args)
    return step.context["result"]


def outcome(step):
    """The outcome the last run said (shop_run's `Ran`)."""
    return step.context["result"].outcome
