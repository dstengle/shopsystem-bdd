"""The clusters' steps of features/epics.feature (b1215, r37-r41): `the item i1 belongs to the capability c1` given
(its file says `capability: area-c1`), and the Thens read from what `work epic clusters` printed, each cluster's
heading `## Cluster N` followed by a row `| <id> | <capability> | <title> |` of each idea it holds. A cluster cN a Then
names is the printed cluster the first Then of it finds holding the thing it names; a later Then of cN reads that same
cluster. Named after epics_handlers_then.py so that `vocab.load_handlers` loads it later: its handlers are tried first
and give the step back (False) outside the clusters' scenarios."""
import re
import sys

E = sys.modules["shop_epics_world"]
local = sys.modules["shop_work_queue_world"].local


def clustered(step):
    return E.mine(step) and step.context.get("requested", [""])[0] == "epics.show clusters"


def printed(step):
    """[each cluster printed, in order: [(item id, capability cell)]], the run said returned."""
    done = step.context["result"]
    assert E.outcome(step) in ("returned", "done"), (step.text, done.stderr)
    out = []
    for line in done.stdout.splitlines():
        if re.match(r"^## Cluster \d+", line):
            out.append([])
        row = re.match(r"^\| ([ib]\d+) \| ([\w-]+) \|", line)
        if row and out:
            out[-1].append(row.groups())
    return out


def row(step, name):
    """(the cluster's index, the capability cell) of the item's row; None when no cluster holds it."""
    for at, rows in enumerate(printed(step)):
        for ident, capability in rows:
            if ident == E.item_name(name):
                return at, capability
    return None


@local("GivenDoes")
def given_belongs(step):
    """`the item i1 belongs to the capability c1`: its file is written with `capability: area-c1`."""
    if not E.mine(step) or step.term != "belong":
        return False
    E.world(step)["capabilities"][step.names[0]] = E.capability_name(step.names[-1])
    return None


@local("ThenDoes")
def then_does(step):
    """`the cluster c1 holds the item i1`: the item's row is in the cluster c1 stands for; `the item i1 belongs to the
    capability c1`: its row gives the capability."""
    if not clustered(step) or step.term not in ("holds", "belong"):
        return False
    first, second = step.names[0], step.names[-1]
    if step.term == "belong":
        found = row(step, first)
        assert found and found[1] == E.capability_name(second), (step.text, step.context["result"].stdout)
        return None
    found = row(step, second)
    assert found is not None, (step.text, step.context["result"].stdout)
    bound = E.world(step).setdefault("clusters", {}).setdefault(first, found[0])
    assert found[0] == bound, (step.text, step.context["result"].stdout)
    return None


@local("ThenPrints")
def then_returns(step):
    """`the epics service returns the item i1`: a cluster holds its row; `... returns the capability c1`: a row gives
    it."""
    if not clustered(step):
        return False
    if step.nps[0].startswith("the capability "):
        cells = [capability for rows in printed(step) for _, capability in rows]
        assert E.capability_name(step.names[0]) in cells, (step.text, step.context["result"].stdout)
        return None
    assert row(step, step.names[0]) is not None, (step.text, step.context["result"].stdout)
    return None


@local("ThenPrintsNot")
def then_returns_not(step):
    """`the epics service does not return the item i1`: no cluster holds its row."""
    if not clustered(step):
        return False
    assert row(step, step.names[0]) is None, (step.text, step.context["result"].stdout)
    return None
