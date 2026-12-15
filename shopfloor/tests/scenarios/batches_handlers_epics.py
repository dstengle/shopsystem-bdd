"""Epics in batches' scenarios (b1210; batches r246, r247): "an epic e1", its status and rank, "the epic e1 holds the
item i2" and "no epic holds the item i1" kept in the scenario's `batch_epics`, which batches_handlers_reread writes as
the epic files `epic-N` (`write_epics`), an epic no Given gives a status `started`. The pick's own epic lines
(r241-r243, the started epic as the person's go-ahead) are retired (i1632, decision 0213): their Givens of an epic
outranking another and their Then of an item preceding another went with them."""
import sys

import epic
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts


def epics(step):
    return step.context.setdefault("batch_epics", {"epics": {}, "loose": []})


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
