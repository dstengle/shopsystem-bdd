"""Epics in batches' pick (b1210, batches r241-r243): "an epic e1", its status and rank, "the epic e1 holds the item
i2", "no epic holds the item i1" and "the epic e2 outranks the epic e3" kept in the scenario's `batch_epics` and, before
`work batch start`'s world is prepared (batches_world's `BEFORE_START`), written as the epic files `epic-N`. An epic
no Given gives a status is `started`, so its rank alone orders its items against another started epic's; one outranked
takes the rank after the epic that outranks it.

An item an epic holds or no epic holds that the Givens leave `idea`, the default, is written `ready`, with a passing line and rated
above every other ready item (`HIGH`), and `.shop/delivery.toml` sets `batch_size = 1`: the pick takes one item, so
"the item i2 precedes the item i3" holds when i2 is allocated (`in-batch`) and i3, ranked before it in the backlog,
is left `ready`; "does not precede" when that is not so (an item no Given makes ready is passed over by no pick)."""
import sys

import epic
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
HIGH = {"value": "high-value", "urgency": "high-urgency"}       # a score above every other ready item's


def epics(step):
    if hook not in T.BEFORE_START:
        T.BEFORE_START.append(hook)
    return step.context.setdefault("batch_epics", {"epics": {}, "loose": [], "outranks": []})


def held(step, name):
    return epics(step)["epics"].setdefault(name, {"status": None, "rank": None, "items": []})


@four("GivenK", "epic", "batches")
def an_epic(step):
    held(step, step.names[0])


@four("GivenK_A", "epic", "batches")
def epic_attribute(step):
    """`the status of the epic e1 is v`, `the rank of the epic e1 is n`."""
    value = step.values[0].strip("`")
    held(step, step.names[0])[step.attribute] = int(value) if step.attribute == "rank" else value


@four("GivenDoes", "holds", "batches")
def holds(step):
    """`the epic e1 holds the item i2`; `no epic holds the item i1`."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("epic", "item"):
        return False
    if n1 is None:
        epics(step)["loose"].append(n2)
    else:
        held(step, n1)["items"].append(n2)


@four("GivenDoesNot", "holds", "batches")
def holds_not(step):
    """`the epic e5 does not hold the item i5`: the item in no epic, its status the default."""
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) != ("epic", "item"):
        return False


@four("GivenDoes", "outrank", "batches")
def outranks(step):
    (_, n1), (_, n2) = parts(step)
    held(step, n2)
    epics(step)["outranks"].append((n1, n2))


def hook(step):
    """Under `work batch start`: the epic files, the competing items made ready and rated high, one item a batch."""
    found = step.context.get("batch_epics")
    if not found:
        return
    for first, then in found["outranks"]:
        had = found["epics"]
        had[then]["rank"] = had[then]["rank"] or (had[first]["rank"] or 1) + 1
    write_epics(step, found)
    competing = found["loose"] + [i for had in found["epics"].values() for i in had["items"]]
    for name in competing:
        if T.status_of(step, name) in (None, "idea"):     # an item Given leaves idea, the default
            B.write_item(step, name, status="ready", **HIGH)
            sys.modules["shop_readiness_world"].give_lines(step, name, sys.modules["shop_readiness_world"].PASSING)
    step.context["delivery"] = "batch_size = 1\n" + step.context.get("delivery", T.DELIVERY)


def write_epics(step, found):
    """The epic file `epic-N` of each epic `eN` the Givens name, `started` unless a Given says otherwise."""
    lay = layout.located(step.repo)
    for name, had in found["epics"].items():
        number = int(name[1:])
        made = epic.Epic("epic-%d" % number, "epic/ex.com/prod/ctx/epic-%d" % number, had["status"] or "started",
                         "Title of %s" % name, "Goal of %s." % name, [], [B.ident(i) for i in had["items"]],
                         had["rank"])
        lay.epics.mkdir(parents=True, exist_ok=True)
        (lay.epics / ("%d.md" % number)).write_text(epic.render(made))


@four("ThenDoes", "precede", "batches")
@four("ThenDoesNot", "precede", "batches")
def precedes(step):
    """The first item allocated and the second, ready, passed over for it."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("item", "item"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    first, then = (W.field(B.item_file(step, n), "status") for n in (n1, n2))
    assert ((first, then) == ("in-batch", "ready")) != (step.template == "ThenDoesNot"), (step.text, first, then)
