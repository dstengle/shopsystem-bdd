"""Handlers of batches' scenarios of the order a batch takes the ready items of epics in (r527-r529, i1800), first in
their keys' chains. The Givens are kept (`world`) and written by the When: the scenario's items, later items and
prerequisites numbered `b1`, `b2`, ... in the rank order the Givens say (`_ranked`), each with the status and go-ahead
said of it and a passing line of its own (batches_handlers_dependents' `LINES`), an epic file for each epic, the
epics ranked as their first items are, so that the pick goes over the items in the backlog's order, and a review limit
none of them exceeds. `work batch start` then runs on batches_world's world, whose own ready item, in no
epic, ranks after them all. The Thens read the tasks of the batch's plan, numbered in the order the pick took them."""
import sys

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
GROUPS = {"r527", "r528", "r529"}
ITEMS = ("item", "later item", "prerequisite")
DELIVERY = T.DELIVERY + "\n[review]\nsize = 5000\n"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler of this module's scenarios alone put first in its key's chain."""
    def mark(fn):
        def run(step):
            return fn(step) if mine(step) else False
        F.four(template, term, "batches")(run)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("spread", {"items": {}, "epics": {}, "after": [], "on": {}, "needs": {},
                                              "tasks": {}})


def _sibling(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


@first("GivenK", "item")
@first("GivenK", "later item")
@first("GivenK", "prerequisite")
def an_item(step):
    world(step)["items"][step.names[0]] = {}


@first("GivenK", "epic")
def an_epic(step):
    world(step)["epics"][step.names[0]] = []


@first("GivenK", "dependency")
@first("GivenK", "batch")
def a_thing(step):
    """A dependency, whose ends the Givens after it say; the batch the When opens."""


@first("GivenK_A", "item")
@first("GivenK_A", "later item")
@first("GivenK_A", "prerequisite")
def item_attribute(step):
    """`the status of the item i1 is v`, `the go-ahead of the item i1 is v`: a field of the item's file."""
    world(step)["items"][step.names[0]][step.attribute.replace("-", "_")] = step.values[0].strip("`")


@first("GivenDoes", "holds")
def holds(step):
    """`the epic e1 holds the item i1`; `no epic holds the later item l1`: no epic file names it."""
    (_, epic), (k2, item) = parts(step)
    assert k2 in ITEMS, step.text
    if epic is not None:
        world(step)["epics"][epic].append(item)


@first("GivenDoes", "follow")
def follows(step):
    """`the item i2 follows the item i1` in rank order; `the later item l1 follows no item in the epic e1`: it is the
    first of its epic, whose only item it is."""
    (_, later), (k2, earlier) = parts(step)[:2]
    if k2 in ITEMS:
        world(step)["after"].append((later, earlier))


@first("GivenDoes", "has")
def has(step):
    """`the item i1 has the dependency d1`; `the item i1 has no dependency`: none is written."""
    (_, item), (_, dependency) = parts(step)
    if dependency is not None:
        world(step)["needs"].setdefault(item, []).append(dependency)


@first("GivenDoes", "on")
def depends_on(step):
    """`the dependency d1 is on the prerequisite p1`."""
    (_, dependency), (_, item) = parts(step)
    world(step)["on"][dependency] = item


@first("GivenDoes", "meet")
@first("GivenDoes", "pass")
@first("GivenDoesNot", "exceed")
def passes(step):
    """The line the When gives each item passes the bar; its review limit holds them all."""


def _ranked(step):
    """The scenario's items in the rank order the Givens say: each after every item it follows."""
    found, out = world(step), []
    while len(out) < len(found["items"]):
        out.append(next(n for n in found["items"] if n not in out and all(
            earlier in out for later, earlier in found["after"] if later == n)))
    return out


def _file(step, name):
    """The item's name in batches_world, `i<k>` of its place in the rank order: its file is `b<k>`."""
    return "i%d" % (_ranked(step).index(name) + 1)


@first("WhenRuns", "`work batch start`")
def opens(step):
    found, applied = world(step), _sibling("batches_handlers_applied")
    sys.modules["shop_readiness_world"].codify(step)
    step.context["delivery"] = DELIVERY
    step.context["own_line"] = applied.PASS     # the world's own item's line, sharing no trigger with the others
    for name, line in zip(_ranked(step), _sibling("batches_handlers_dependents").LINES, strict=True):
        needs = [B.ident(_file(step, found["on"][d])) for d in found["needs"].get(name, [])]
        B.write_item(step, _file(step, name), depends_on=needs, **found["items"][name])
        sys.modules["shop_readiness_world"].give_lines(step, _file(step, name), line, capability=applied.CAP)
    _sibling("batches_handlers_epics").write_epics(step, {"epics": {
        name: {"status": None, "rank": min(_ranked(step).index(i) for i in items) + 1,
               "items": [_file(step, i) for i in items]} for name, items in found["epics"].items()}})
    T.before_start(step)
    T.prepare(step)
    T.run_batch(step, "start")


@first("ThenDoes", "has")
def has_task(step):
    """`the item i2 has the task t2`: the item's row in the plan, its number kept as the task's place."""
    (k1, item), (k2, task) = parts(step)
    assert k1 in ITEMS and k2 == "task", step.text
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    row = _sibling("batches_handlers_applied")._row(step, _file(step, item))[0]
    assert row, (step.text, done.stdout, done.stderr)
    world(step)["tasks"][task] = int(row[1:])


@first("ThenDoes", "keep")
@first("ThenDoes", "write")
def keeps_task(step):
    """`the batches service keeps the task t2`: the batch's plan is kept; whose task it is the next Then reads."""
    done = step.context["result"]
    assert (step.repo / T.plan_rel(step, "b1")).is_file(), (step.text, done.stdout, done.stderr)


@first("ThenDoes", "follow")
def follows_task(step):
    (_, later), (_, earlier) = parts(step)
    tasks = world(step)["tasks"]
    assert tasks[later] > tasks[earlier], (step.text, tasks, step.context["result"].stdout)
