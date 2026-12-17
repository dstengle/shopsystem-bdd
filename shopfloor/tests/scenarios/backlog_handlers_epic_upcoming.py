"""items' upcoming work by epic (r174, i1618, i1687): "an epic e1" and "the epic e1 holds the item i1" written as the
epic file `epic-<n>` holding the item's file name; and what `work backlog` printed of them: the item's row gives the
epic, and its upcoming section lists the item under the epic."""
import re
import sys

import epic
from plumbing import layout

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

MINE = ("items",)
HEADING = "## upcoming by epic\n"


def held(step):
    return step.context.setdefault("backlog epics", {})


def name_of(scenario_epic):
    return "epic-%d" % int(scenario_epic[1:])


def write_epics(step):
    """The epic file of each epic the Givens name, `started`, holding the file names of its items."""
    lay = layout.located(step.repo)
    lay.epics.mkdir(parents=True, exist_ok=True)
    for name, items in held(step).items():
        number = int(name[1:])
        made = epic.Epic(name_of(name), "epic/ex.com/prod/ctx/%s" % name_of(name), "started", "Title of %s" % name,
                         "Goal of %s." % name, [], [B.ident(i) for i in items])
        (lay.epics / ("%d.md" % number)).write_text(epic.render(made))


@four("GivenK", "epic", *MINE)
def an_epic(step):
    held(step).setdefault(step.names[0], [])
    write_epics(step)


@four("GivenDoes", "hold", *MINE)
@four("GivenDoes", "holds", *MINE)
def holds(step):
    """`the epic e1 holds the item i1`."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("epic", "item"):
        return False
    held(step).setdefault(n1, []).append(n2)
    write_epics(step)


def listed(step):
    """The stdout of the `work backlog` run, which succeeded."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    assert W.runs(step)[-1]["args"][1:2] == ["backlog"], (step.text, W.runs(step)[-1]["args"])
    return done.stdout


def upcoming(stdout):
    """{epic name: [item file names]} of the upcoming section `work backlog` printed."""
    out, at = {}, None
    for line in stdout.partition(HEADING)[2].splitlines():
        found = re.match(r"### (epic-\d+) ", line)
        if found:
            at = out.setdefault(found.group(1), [])
        found = re.match(r"- (b\d+) \"", line)
        if found and at is not None:
            at.append(found.group(1))
    return out


@four("ThenDoes", "hold", *MINE)
@four("ThenDoes", "holds", *MINE)
def holds_listed(step):
    """`the epic e1 holds the item i1`: the item's row gives the epic, and the upcoming section lists it under it."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("epic", "item"):
        return False
    stdout = listed(step)
    line = B.row(stdout, n2)
    assert line is not None and name_of(n1) in B.cells(line), (step.text, stdout)
    assert B.ident(n2) in upcoming(stdout).get(name_of(n1), []), (step.text, stdout)


@four("ThenPrints", "`work`", *MINE)
def returns_listed(step):
    """`the backlog service returns the epic e1`: the upcoming section lists it, each item it holds under it."""
    k, name = F.kind(step.nps[0])
    if k != "epic" or W.runs(step)[-1]["args"][1:2] != ["backlog"]:
        return False
    found = upcoming(listed(step)).get(name_of(name))
    assert found is not None, (step.text, step.context["result"].stdout)
    assert [B.ident(i) for i in held(step)[name]] == found, (step.text, found)
