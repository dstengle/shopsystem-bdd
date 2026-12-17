"""The step bindings of the scenarios of an arm's node settings in features/evaluations.feature, imported whole by
test_evaluations: an evaluation run over the home of evaluation_world, whose variation sets a node setting
(`NODES`, its evaluation's) and whose baseline sets none. The arm a Given gives a node setting is the variation, the
other the baseline; the stand-in shop program keeps the delivery settings of the checkout it was run in with each
request, which is read for the request that ran the batch of the attempt."""
import tomllib

from evaluation_facts import linked, said_of
from evaluation_runs import batch_of
from evaluation_world import EVALUATION
from pytest_bdd import parsers, then

import report

NODES = tomllib.loads(EVALUATION % 10)["variation"]["nodes"]     # {graph node: what the variation sets of it}


def ident_with(world, kind, x):
    """The ident of the attempt that has the `kind` `x`: of the arm that has it, the variation where a Given gives
    that arm a node setting."""
    [a] = [s for s, o in said_of(world, "attempt", kind) if o == x]
    [arm] = [s for s, o in said_of(world, "arm", "attempt") if o == a]
    return "greet.%s.1" % ("variation" if linked(world, arm, "node setting") else "baseline")


@then(parsers.re(r"^the checkout (?P<c>\w+) has the delivery settings (?P<d>\w+)$"))
def has_settings(world, c, d):
    """The delivery settings the shop program was run on for the batch of the attempt with the checkout `c`."""
    assert world["code"] == 0, (world["out"], world["err"])
    ident = ident_with(world, "checkout", c)
    batch = world["home"].kept()[ident]["batch"]
    ran = [r for r in world["home"].requests("work", "batch")
           if r["argv"][2] in ("run", "node") and batch_of(r) == batch]
    assert ran and all(r["settings"] is not None for r in ran), ran
    world["kinds"][d] = "delivery settings"
    world.setdefault("settings", {})[d] = (ident, [tomllib.loads(r["settings"]) for r in ran])


@then(parsers.re(r"^the delivery settings (?P<d>\w+) holds the node setting (?P<n>\w+)$"))
def holds_setting(world, d, n):
    """Each node setting of the arm, as a table `[nodes."<graph node>"]` of the delivery settings."""
    assert world["kinds"][n] == "node setting"
    ident, read = world["settings"][d]
    assert all(r.get("nodes") == NODES for r in read), read
    world["held"][n] = ident


@then(parsers.re(r"^the evaluations service keeps the node setting (?P<n>\w+)$"))
def keeps_setting(world, n):
    """The node settings of the arm of the attempt that held it, in the evaluation's plan."""
    plan = report.held(world["home"].folder)[0]
    assert plan["arms"][world["held"][n].split(".")[1]]["nodes"] == NODES, plan["arms"]


__all__ = [n for n in dir() if n.startswith("pytestbdd_")]
