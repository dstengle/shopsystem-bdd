"""Handlers of features/epics.feature (b1208): the Givens of epics, items, quotes and dependencies kept in the
scenario's world (epics_world), and the request run as `work epic open`, `start`, `join`, `remove`, `close`, `show`
or another of its commands once the world is written. Each takes a step only in a scenario of the epics capability (`mine`), through
work_queue_world's `local` table, so it is tried before another capability's handler of the same key."""
import importlib.util
import sys
from pathlib import Path

import scenarios

HERE = Path(scenarios.__path__[0])


def shared(name, file):
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, HERE / file)
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


shared("shop_work_queue_world", "work_queue_world.py")
shared("shop_backlog_world", "backlog_world.py")
E = shared("shop_epics_world", "epics_world.py")
local = sys.modules["shop_work_queue_world"].local
ALL = ("draft", "started", "closed")


def given_thing(step):
    """`an epic e1`, `an item i1`, `a prerequisite p1`, `a quote q1`; a title, a goal, a dependency, a session or a
    follow-up (the item the request writes) is only named."""
    if not E.mine(step):
        return False
    world, name = E.world(step), step.names[0]
    if step.kind == "epic":
        E.held(step, name)
    elif step.kind in ("item", "prerequisite") and name not in world["items"]:
        world["items"].append(name)
    elif step.kind == "quote" and name not in world["quotes"]:
        world["quotes"].append(name)
    return None


for _kind in ("epic", "item", "prerequisite", "quote", "title", "goal", "dependency", "release note", "follow-up",
              "session"):
    local("GivenK", _kind)(given_thing)


@local("GivenK_A", "epic")
def given_status(step):
    """`the status of the epic e1 is v`; `... is not v`: `started`, or `draft` when v is `started`; `the rank of the
    epic e1 is n`."""
    if not E.mine(step):
        return False
    if step.attribute == "rank":
        E.held(step, step.names[0])["rank"] = int(step.values[0].strip("`"))
        return None
    value = step.values[0].strip("`")
    if " is not " in step.text:
        value = "started" if value != "started" else "draft"
    assert value in ALL, step.text
    E.held(step, step.names[0])["status"] = value
    return None


@local("GivenK_A", "item")
@local("GivenK_A", "prerequisite")
def given_value(step):
    """`the value of the item i1 is v`, `the status of the item i1 is v` (of a prerequisite too): what its file is
    written with; `the status of ... is not v`: the first status that is not v."""
    if not E.mine(step) or step.attribute not in ("value", "status"):
        return False
    value = step.values[0].strip("`")
    if step.attribute == "status" and " is not " in step.text:
        value = next(s for s in E.STATUSES if s != value)
    E.world(step)["values" if step.attribute == "value" else "statuses"][step.names[0]] = value
    return None


@local("GivenDoes")
def given_does(step):
    """`the epic e1 has the title t1` (a goal, a quote), `the epic e1 holds the item i1`, `the dependency d1 is on
    the prerequisite p1`, `the item i1 has the dependency d1`, `x exists`; `no epic holds the item i1`, the default."""
    if not E.mine(step):
        return False
    world, subject = E.world(step), step.subject or ""
    if step.term == "exist" or subject == "no epic":
        return None
    first, second = step.names[0], step.names[-1]
    if subject.startswith("the release note ") and step.term == "holds":    # delivered since the release tag
        world["noted"].append(second)
    elif subject.startswith("the epic ") and step.term == "holds" and second.startswith("r"):
        return None     # `holds no item in the release note r1`: no item of the epic is delivered
    elif subject.startswith("the epic ") and step.term == "holds":
        E.held(step, first)["items"].append(second)
    elif subject.startswith("the epic ") and step.term == "has":
        kind = step.nps[0].split()[1]
        had = E.held(step, first)
        if kind == "quote":
            had["quotes"].append(second)
        else:
            had[kind] = second
    elif subject == "no question" and step.term == "on":
        return None     # `no question is on the item i1`: an item is written with none
    elif subject.startswith("the question ") and step.term == "on":
        world.setdefault("asked", {}).setdefault(second, []).append(first)     # epics r44, r45 (i1631)
    elif subject.startswith("the dependency ") and step.term == "on":
        world["deps"][first] = second
    elif subject.startswith("the item ") and step.term == "has":
        world["needs"].setdefault(first, []).append(second)
    else:
        raise AssertionError("not an epics Given: %s" % step.text)
    return None


@local("GivenDoesNot")
def given_does_not(step):
    """`the epic e1 does not exist`: its file not written; `does not hold`, `does not have`: the default."""
    if not E.mine(step):
        return False
    if step.term == "exist" and (step.subject or "").startswith("the epic "):
        E.held(step, step.names[0])["exists"] = False
    return None


@local("WhenRuns")
def when_requests(step):
    """The request run as its `work epic` command: open with the title and goal it names (a default one of each
    unless it is made without it) and each quote, the others on the epic and the item they name."""
    if not E.mine(step):
        return False
    operation = step.context["requested"][0].split(".")[1]
    absent = [a.strip("`") for a in step.context.get("absent", ())]
    named = {n[0]: n for n in step.names}
    if operation == "open":
        target = step.names[0]
        E.held(step, target)["exists"] = False      # the epic the request makes
        E.prepare(step)
        E.world(step)["acted"] = "epic-%d" % (len(list(E.layout.located(step.repo).epics.glob("*.md"))) + 1)
        args = [] if "title" in absent else [E.title_of(named.get("t", "of " + target))]
        args += [] if "goal" in absent else ["--goal", E.goal_of(named.get("g", "of " + target))]
        for name in step.names:
            if name.startswith("q"):
                args += ["--quote", E.quote_name(name)]
        E.run(step, "open", *args)
        return None
    if operation == "show clusters":    # an item no Given gives a status is an idea, so only what a Given says leaves it out
        for name in E.world(step)["items"]:
            E.world(step)["statuses"].setdefault(name, "idea")
    E.prepare(step)
    if operation in ("show roadmap", "draft", "show flow", "show clusters"):
        E.run(step, {"show roadmap": "roadmap", "draft": "note", "show flow": "flow",
                     "show clusters": "clusters"}[operation])
        return None
    if operation == "note follow-up":
        follow_up(step)
        return None
    target = next(n for n in step.names if n.startswith("e"))
    E.world(step)["acted"] = E.epic_name(target)
    if operation in ("join", "remove"):
        item = next(n for n in step.names if n[0] in "ip")
        E.run(step, operation, E.item_name(item), "--to" if operation == "join" else "--from", E.epic_name(target))
    elif operation == "rank":     # the rank the request gives, else the first place
        E.world(step)["rank"] = int(step.values[0].strip("`")) if step.values else 1
        E.run(step, operation, E.epic_name(target), str(E.world(step)["rank"]))
    else:
        E.run(step, operation, E.epic_name(target))
    return None


def follow_up(step):
    """`work epic follow-up` of the follow-up the request names, from the item the Givens made (the When names the
    follow-up twice); the follow-up is the item it wrote, `iN` of its `iN idea` line, and the epic acted on the one
    that holds the item."""
    follow, source = next(n for n in step.names if n.startswith("f")), E.world(step)["items"][0]
    E.world(step)["acted"] = next((E.epic_name(n) for n, had in E.world(step)["epics"].items()
                                   if source in had["items"]), None)     # in no epic (r42)
    done = E.run(step, "follow-up", "Title of the follow-up %s" % follow, "--from", E.item_name(source))
    written = E.re.match(r"([ib]\d+) ", done.stdout)
    if written:
        E.world(step)["follow_ups"][follow] = written.group(1)
