"""items' upcoming work by epic and product feature (r142, r143, i1618): "an epic e1" and "the epic e1 holds the item
i1" written as the epic file `epic-<n>` holding the item's file name; "the item i1 moves forward no product feature",
the item written with no `feature:`; and what `work backlog` printed of them: the item's row gives the epic (and the
product feature it moves forward), and its upcoming section lists the item under the epic and the feature."""
import re
import sys

import epic
from plumbing import layout

F = sys.modules["shop_world_four"]
four, parts = F.four, F.parts
B, W = sys.modules["shop_backlog_world"], sys.modules["shop_work_queue_world"]

MINE = ("items",)
NO_FEATURE = "no product feature"     # what the upcoming section names the group of an item that moves none forward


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


@four("GivenDoes", "move forward", *MINE)
@four("GivenDoes", "moves forward", *MINE)
def moves_none(step):
    """`the item i1 moves forward no product feature`: its file has no `feature:`."""
    if not step.text.endswith(" " + NO_FEATURE):
        return False
    B.write_item(step, parts(step)[0][1], feature=None)


def listed(step):
    """The stdout of the `work backlog` run, which succeeded."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    assert W.runs(step)[-1]["args"][1:2] == ["backlog"], (step.text, W.runs(step)[-1]["args"])
    return done.stdout


def upcoming(stdout):
    """{epic name: {feature or NO_FEATURE: [item file names]}} of the upcoming section `work backlog` printed."""
    out, at = {}, None
    section = stdout.partition("## upcoming by epic and feature\n")[2]
    for line in section.splitlines():
        found = re.match(r"### (epic-\d+) ", line)
        if found:
            at = out.setdefault(found.group(1), {})
        found = re.match(r"- (.+?): (.+)$", line)
        if found and at is not None:
            at[found.group(1)] = re.findall(r"\b(b\d+) \"", found.group(2))
    return out


def grouped(step, item):
    """(epic, feature) the upcoming section lists the item under, or None."""
    for name, features in upcoming(listed(step)).items():
        for feature, items in features.items():
            if B.ident(item) in items:
                return name, feature
    return None


def feature_of(step, item):
    """The product feature the item's file names, or None."""
    return W.field(B.item_file(step, item), "feature") if B.item_rel(step.context, item) else None


@four("ThenDoes", "hold", *MINE)
@four("ThenDoes", "holds", *MINE)
def holds_listed(step):
    """`the epic e1 holds the item i1`: the item's row gives the epic, and the upcoming section lists it under it."""
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) != ("epic", "item"):
        return False
    line = B.row(listed(step), n2)
    assert line is not None and name_of(n1) in B.cells(line), (step.text, step.context["result"].stdout)
    got = grouped(step, n2)
    assert got is not None and got[0] == name_of(n1), (step.text, got)


@four("ThenPrints", "`work`", *MINE)
def returns_listed(step):
    """`the backlog service returns the epic e1` (each item it holds listed under it, a product feature or none) or
    `... the product feature p1` (each item that moves it forward listed under it, its row giving it)."""
    k, name = F.kind(step.nps[0])
    if k not in ("epic", "product feature") or W.runs(step)[-1]["args"][1:2] != ["backlog"]:
        return False
    stdout = listed(step)
    if k == "epic":
        features = upcoming(stdout).get(name_of(name))
        assert features is not None, (step.text, stdout)
        for item in held(step)[name]:
            want = feature_of(step, item) or NO_FEATURE
            assert B.ident(item) in features.get(want, []), (step.text, want, stdout)
        return None
    said = "feature-%s" % name
    movers = [i for i, f in step.context.get("item_fields", {}).items() if f.get("feature") == said]
    assert movers, (step.text, "no item moves %s forward" % said)
    for item in movers:
        line = B.row(stdout, item)
        assert line is not None and said in B.cells(line), (step.text, stdout)
        got = grouped(step, item)
        assert got is not None and got[1] == said, (step.text, got)
