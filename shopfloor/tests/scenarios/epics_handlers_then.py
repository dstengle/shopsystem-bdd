"""The Thens of features/epics.feature (b1208), beside epics_handlers.py: a refusal said and naming what it names, the
epic the run kept and committed read back from its file (its title, goal, quotes, status and items), and what
`work epic show` printed (the epic, its title, goal and quotes, and a table row of each item with its status, each
item after the item it depends on). Each takes a step only in a scenario of the epics capability."""
import re
import sys

from vocab import handler

E = sys.modules["shop_epics_world"]
W = sys.modules["shop_work_queue_world"]
local = W.local
PARAMETERS = {"t": "title", "g": "goal"}


def refused(step):
    done = step.context["result"]
    assert E.outcome(step) == "refused", (step.text, done.stderr)
    assert W.head(step.repo) == step.context["head"], (step.text, "a refused run committed")
    return done.stderr


def kept(step, name):
    """The epic the run kept: said done, its file in the run's commit; read back."""
    done = step.context["result"]
    assert E.outcome(step) == "done", (step.text, done.stderr)
    rel = E.epic.rel_of(step.repo, E.acted(step, name))
    assert W.head(step.repo) != step.context["head"] and rel in W.committed(step.repo), (step.text,
                                                                                        W.committed(step.repo))
    found = E.read(step, name)
    if "rank" in E.world(step):     # the epic ranked has the rank the request gave
        assert found.rank == E.world(step)["rank"], (step.text, found.rank)
    return found


def said(name):
    """How the CLI names a thing the scenario named: an epic `epic-N`, an item `bN`, a title or a goal by its word."""
    if name[0] == "e":
        return E.epic_name(name)
    if name[0] in "ip":
        return E.item_name(name)
    return PARAMETERS[name[0]]


def has_origin(step):
    """`the origin o1 names the item i1`, then `the follow-up f1 has the origin o1` (r47): the follow-up's header, read
    back, has under `origin:` the item it was noted from."""
    assert E.outcome(step) == "done", (step.text, step.context["result"].stderr)
    world = E.world(step)
    if (step.subject or "").startswith("the origin "):
        world["origin"] = step.names[-1]
        follow = next(iter(world["follow_ups"]))
    else:
        follow = step.names[0]
    found = E.backlog_items.find(step.repo, E.said_item(step, follow)).origin
    assert found == E.item_name(world["origin"]), (step.text, found)


@local("ThenDoes")
def then_does(step):
    """refuses, names, keeps (write), sets the status of, has, holds, precedes."""
    if not E.mine(step):
        return False
    if "the origin " in step.text:
        return has_origin(step)
    if step.term == "refuse":
        refused(step)
    elif step.term == "name":
        name = step.names[0] if step.names else re.search(r"`--(\w+)`", step.nps[0]).group(1)[0] + "1"
        assert re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(said(name)), refused(step)), (step.text,
                                                                                          step.context["result"].stderr)
    elif step.term == "write" and step.names[0].startswith("f"):     # a follow-up in no epic: its item's file (r47)
        rel = E.backlog_items.rel_of(step.repo, E.said_item(step, step.names[0]))
        assert rel in W.committed(step.repo), (step.text, W.committed(step.repo))
    elif step.term == "write":
        kept(step, step.names[0])
    elif step.term == "set":
        assert kept(step, step.names[0]).status == step.values[0].strip("`"), step.text
    elif step.term == "has" and E.outcome(step) == "refused":     # the title or goal the refused epic lacks
        kind = PARAMETERS[step.names[1][0]]
        assert kind in refused(step), (step.text, step.context["result"].stderr)
    elif step.term == "has":
        found, other = E.read(step, step.names[0]), step.names[1]
        if other[0] == "t":
            assert found.title == E.title_of(other), (step.text, found.title)
        elif other[0] == "g":
            assert found.goal == E.goal_of(other), (step.text, found.goal)
        else:
            assert E.quote_name(other) in found.quotes, (step.text, found.quotes)
    elif step.term == "holds" and roadmap(step):    # the item's row in the epic's part of the roadmap
        assert E.item_name(step.names[1]) in parts(step).get(E.epic_name(step.names[0]), []), step.text
    elif step.term == "holds":
        assert E.said_item(step, step.names[1]) in kept(step, step.names[0]).items, step.text
    elif step.term == "precede" and drafted(step):     # the epic's heading before the item's line
        rows = noted(step)
        first, then = said(step.names[0]), said(step.names[1])
        assert first in rows and then in rows and rows.index(first) < rows.index(then), (step.text, rows)
    elif step.term == "precede":
        rows = rows_of(step)
        first, then = (E.item_name(n) for n in step.names)
        assert first in rows and then in rows and rows.index(first) < rows.index(then), (step.text, rows)
    elif step.term == "on" and (step.subject or "").startswith("the question "):     # r44 (i1631)
        found = E.backlog_items.find(step.repo, E.item_name(step.names[-1]))
        assert (found.question or "").strip() == E.question_of(step.names[0]), (step.text, found.question)
    else:
        return False
    return None


@local("ThenDoesNot")
def then_does_not(step):
    """`the epic e2 does not hold the item i1`: the epic the run kept holds it no more."""
    if not E.mine(step) or step.term != "holds":
        return False
    assert E.item_name(step.names[1]) not in kept(step, step.names[0]).items, step.text
    return None


@handler("ThenK_A", "epic")
@local("ThenK_A", "epic")
def then_status(step):
    """`the status of the epic e1 is v`: as its file says."""
    if not E.mine(step):
        return False
    assert E.read(step, step.names[0]).status == step.values[0].strip("`"), step.text
    return None


@local("ThenK_A", "item")
def then_item_value(step):
    """`the value of the item i1 is v`, `the status of the item i1 is v`: as its file in the repository says."""
    if not E.mine(step) or step.attribute not in ("value", "status"):
        return False
    found = E.backlog_items.find(step.repo, E.item_name(step.names[0]))
    assert getattr(found, step.attribute) == step.values[0].strip("`"), (step.text, found)
    return None


def rows_of(step):
    """The item ids of `work epic show`'s table, in order."""
    done = step.context["result"]
    assert E.outcome(step) == "returned" or E.outcome(step) == "done", (step.text, done.stderr)
    return [m.group(1) for m in re.finditer(r"^\| ([ib]\d+) \|", done.stdout, re.MULTILINE)]


def shown(step, name, np):
    """Whether `work epic show` printed the thing: an epic's id, a title, a goal or a quote; an item's row; an item's
    status in its row."""
    out = step.context["result"].stdout
    if drafted(step):
        return noted_shown(step, name, np)
    if name[0] == "f":      # a flow step: the step in the row of the item it is of
        return flowed(step, name) in STEPS
    if np.startswith("the status of the epic "):     # its heading, `## epic-N "<title>" (<status>, ...)`
        head = re.search(r'^## %s ".*" \(([\w-]+),' % E.epic_name(name), out, re.MULTILINE)
        return head is not None and head.group(1) == E.held(step, name)["status"]
    if np.startswith("the status of "):
        row = re.search(r"^\| %s \| ([\w-]+) \|" % E.item_name(name), out, re.MULTILINE)
        return row is not None and row.group(1) == E.status_of(name)
    if name[0] in "ip":
        return E.item_name(name) in rows_of(step)
    if np.startswith("the question "):     # the question an item's row asks the person (r44)
        return re.search(r"^\| [ib]\d+ \| [\w-]+ \| ask the person: %s \|" % re.escape(E.question_of(name)), out,
                         re.MULTILINE) is not None
    word = {"e": E.epic_name, "t": E.title_of, "g": E.goal_of, "q": E.quote_name}[name[0]](name)
    return re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(word), out) is not None


STEPS = ("refine item", "ask the person", "shape item", "ready item", "batch item")


def flowed(step, name):
    """The step `work epic flow` printed in the row of the item the flow step fN is of: the Givens' Nth item; of
    `ask the person`, the words before the question."""
    item = E.item_name(E.world(step)["items"][E.number(name) - 1])
    row = re.search(r"^\| %s \| [\w-]+ \| ([\w ]+?)(?:: [^|]*)? \|" % item, step.context["result"].stdout,
                    re.MULTILINE)
    return row and row.group(1)


@handler("ThenK_A", "flow step")
@local("ThenK_A", "flow step")
def then_instruction(step):
    """`the instruction of the flow step f1 is v`: the step of its item's row of the flow."""
    if not E.mine(step):
        return False
    assert flowed(step, step.names[0]) == step.values[0].strip("`"), (step.text, step.context["result"].stdout)
    return None


def drafted(step):
    return step.context["requested"][0] == "epics.draft"


def noted(step):
    """The release note `work epic note` printed, in order: each epic's `epic-N` (its heading) and each item's id."""
    out = []
    for line in step.context["result"].stdout.splitlines():
        head = re.match(r'^### (epic-\d+) ".*" \(([\w-]+)\)$', line)
        row = re.match(r"^- \*\*.*\*\* \(([ib]\d+)\)\.$", line)
        out += [head.group(1)] if head else [row.group(1)] if row else []
    return out


def noted_shown(step, name, np):
    """Whether the release note gave the epic (its heading), the item (its line) or the epic's status (in its
    heading, as the epic's file says)."""
    out = step.context["result"].stdout
    if np.startswith("the status of the epic "):
        head = re.search(r'^### %s ".*" \(([\w-]+)\)$' % E.epic_name(name), out, re.MULTILINE)
        return head is not None and head.group(1) == E.held(step, name)["status"]
    return said(name) in noted(step)


def roadmap(step):
    return step.context["requested"][0] == "epics.show roadmap"


def parts(step):
    """The roadmap `work epic roadmap` printed: {each epic's `epic-N`, in the order printed: its item ids}."""
    out, found = {}, None
    for line in step.context["result"].stdout.splitlines():
        head = re.match(r"^## (epic-\d+) ", line)
        found = head.group(1) if head else (None if line.startswith("## ") else found)
        if head:
            out[found] = []
        row = re.match(r"^\| ([ib]\d+) \|", line)
        if row and found:
            out[found].append(row.group(1))
    return out


@local("ThenPrints")
def then_returns(step):
    if not E.mine(step):
        return False
    rows_of(step)
    if not step.names:  # every epic, ordered by rank, in ascending order
        ranked = sorted(E.world(step)["epics"], key=lambda n: E.held(step, n)["rank"])
        assert list(parts(step)) == [E.epic_name(n) for n in ranked], (step.text, list(parts(step)))
        return None
    assert shown(step, step.names[0], step.nps[0]), (step.text, step.context["result"].stdout)
    return None


@local("ThenPrintsNot")
def then_returns_not(step):
    if not E.mine(step):
        return False
    rows_of(step)
    if roadmap(step) and step.names[0][0] in "ip":  # not among the items of any epic of the roadmap
        assert all(E.item_name(step.names[0]) not in rows for rows in parts(step).values()), step.text
        return None
    assert not shown(step, step.names[0], step.nps[0]), (step.text, step.context["result"].stdout)
    return None


@handler("ThenDoes", "precede")
def then_precedes(step):
    """The registry's key of `the prerequisite p1 precedes the item i1`, which the local `then_does` takes first."""
    assert then_does(step) is None, step.text
