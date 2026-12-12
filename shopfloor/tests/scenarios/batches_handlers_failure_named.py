"""Handlers of batches' refused finish naming the failure of the scenario that broke (r367, i1407), first in their
keys' chains: over batches_handlers_parked's `work batch done` of a task whose item's scenario breaks (its tests print
pytest's short summary line of the scenario's test, `FAILED <test> - broken`), the refusal names, after the scenario,
its failure: `failure of <test>:` and the last lines the run printed of it."""
import sys
from pathlib import Path

import batch_broken
from plumbing import layout

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
GROUPS = {"g367", "g444"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def failure(step, scenario):
    """(the header, the failure) the refusal names of the scenario `scenario`: its test's summary line."""
    item = step.context["scenario_of"][scenario]
    lay = layout.located(step.repo)
    test = "%s::%s" % (lay.relative(lay.scenario_test("work-queue")),
                       batch_broken.test_name(step.context["item_fields"][item]["title"]))
    return "failure of %s:" % test, "FAILED %s - broken" % test


def _said(step):
    done = step.context["result"]
    assert done.returncode != 0 or "refused" in done.stderr, (step.text, done.stdout, done.stderr)
    return done.stdout + done.stderr


@first("ThenDoes", "name")
def names_failure(step):
    """`the batches service names the failure f1`: the refusal names a failure, the last lines of a scenario's test."""
    if not mine(step):
        return False
    kind, _ = F.parts(step)[-1]
    if kind != "failure":
        return False
    said = _said(step)
    assert "failure of " in said and "- broken" in said.split("failure of ", 1)[1], (step.text, said)


@first("ThenDoes", "has")
def scenario_has_failure(step):
    """`the scenario s1 has the failure f1`: the failure named is the scenario's own, its test's last lines."""
    if not mine(step):
        return False
    (k1, n1), (k2, _) = F.parts(step)
    if (k1, k2) != ("scenario", "failure"):
        return False
    header, text = failure(step, n1)
    said = _said(step)
    assert "%s\n%s" % (header, text) in said, (step.text, said)
