"""Handlers of batches' lines of a task whose finish is refused for its change, repaired with its refused finishes and
the batch brief (r361-r366, r432, r441, r445, r504, r522, r568, i1407, decision 0193), first in their keys' chains: each `the task t1 has the refused
finish r2` one refusal in a row of the task's finish, the last of them the When's, kept with the When's reason as `work
batch done` keeps it (batch_refusals). The When runs `work batch route <batch> --from batches.finish --outcome refused
--reply <file> --task <task> --json` over batches_world's batch, the reply a refused envelope with the When's reason
naming a file (of a changelog entry mentioning a retired name, g432, the entry); of a breaking scenario (g361), the
envelope of `work batch done --json` itself refused by the item's scenario that breaks (batches_handlers_parked's
tests), run once a refusal in a row. The Thens read the next request: one repair of the task, made by the routing
decision of the scenario's own line, holding the count of the task's refused finishes, the batch brief, and the file the
refusal names or the scenario's test and its failure, never its test file as a file."""
import json
import sys
from pathlib import Path

import batch_broken
import batch_driver
import batch_refusals
from plumbing import layout

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
LINES = {"r362": "batches#r362", "r363": "batches#r363", "r364": "batches#r364", "r365": "batches#r365",
         "r366": "batches#r366", "r361": "batches#r361", "r432": "batches#r432",
         "r441": "batches#r441", "r445": "batches#r445", "r465": "batches#r465", "r504": "batches#r504",
         "r522": "batches#r522", "r568": "batches#r568"}
BROKEN = {"r361", "r465"}     # the groups whose finish `work batch done` itself refuses (g465: batches_handlers_reads' test)
NAMED = {"r432": "changelog entry:batch-1-t1.md",       # a refusal's name of the file, else `file:`
         "r504": "rule:v_aggregate_undeclared",         # of a specification violating a rule, the rule: no file
         "r522": "failure:KeyError: 'shop_world_absent'"}     # of an audit check breaking, its traceback: no file
FILE = "file:src/a.py"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(set(LINES) & set(found.tags))


def world(step):
    return step.context.setdefault("route repair", {"refused": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused finish")
def introduced(step):
    """`a refused finish r2`: made by the When's refusal, which the task's `has` counts."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the refused finish r2`: one more refusal in a row of the task's finish."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = F.parts(step)
    if (k1, k2) != ("task", "refused finish"):
        return False
    world(step)["refused"].append(n2)


@first("GivenDoes", "finish")
def finishing(step):
    """`the driver finishes the task t1`: the request the When's refusal is on, the node batches.finish."""
    if not mine(step):
        return False


def _group(step):
    return next(t for t in _scenario(step).tags if t in LINES)


def _module(stem):
    """A handler module of the glob, by its file's stem."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def _done(step, batch, task):
    """The envelope of `work batch done` refused by the item's scenario that breaks, once a refusal in a row."""
    refused = world(step)["refused"]
    assert len(refused) >= 2, (step.text, refused)
    _module("batches_handlers_parked").batch_done(step)
    for _ in refused[1:]:
        done = T.run_batch(step, "done", batch, task, "--json")
    assert json.loads(done.stdout)["outcome"] == "refused", (step.text, done.stdout, done.stderr)
    return done.stdout


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to finish the task t1 with the `chore breaking` reason`: the task's
    refusals in a row kept with the reason, then `work batch route` of the refused finish, its reply naming the reason
    and a file; of a breaking scenario, `work batch done` refused itself, its envelope the reply."""
    if not mine(step):
        return False
    reason = step.nps[-1].strip("`") if step.nps else step.text.split("`")[1]
    step.context.setdefault("given", {})
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    task = T.task_id(step, step.names[0])
    envelope = T.outside(step) / "finish-refused.json"
    if _group(step) in BROKEN:      # batches_handlers_parked's `work batch done` makes the batch
        envelope.write_text(_done(step, batch, task))
    else:
        T.prepare(step)
        T.ensure_batch(step)
        for _ in world(step)["refused"] or [None]:
            batch_refusals.count(step.repo, "%s-%s" % (batch, task), reason)
        envelope.write_text(json.dumps({"outcome": "refused", "errors": [{"reason": reason, "names": [
            NAMED.get(_group(step), FILE)]}]}))
    done = T.run_batch(step, "route", batch, "--from", "batches.finish", "--outcome", "refused", "--reply",
                       str(envelope), "--task", task, "--json")
    world(step).update(response=json.loads(done.stdout), batch=batch, task=task)


def _repair(step):
    """The one repair the route returned, made by the scenario's own line."""
    found = world(step)["response"]
    assert found["outcome"] == "returned", (step.text, found)
    requests = found["content"]["requests"]
    assert [(r["operation"], r["task"], r["lines"]) for r in requests] == [
        ("implementers.repair", world(step)["task"], [LINES[_group(step)]])], (step.text, found)
    return requests[0]


def _test(step, scenario):
    """The test of the scenario `scenario`, of its item's title in the work-queue feature."""
    item = step.context["scenario_of"][scenario]
    lay = layout.located(step.repo)
    return "%s::%s" % (lay.relative(lay.scenario_test("work-queue")),
                       batch_broken.test_name(step.context["item_fields"][item]["title"]))


@first("ThenDoes", "has")
def then_has(step):
    """`the task t1 has the refused finish r4`: the repair holds the count of the task's refusals in a row; `the batch
    b1 has the batch brief b2`: the brief `work batch start` writes; `the scenario s1 has the failure f1`: the
    scenario's test and its failure, the last lines its run printed of it."""
    if not mine(step):
        return False
    (k1, n1), (k2, _) = F.parts(step)
    found = _repair(step)
    if (k1, k2) == ("task", "refused finish"):
        assert found["refused finish"] == len(world(step)["refused"]), (step.text, found)
    elif (k1, k2) == ("batch", "batch brief"):
        assert found["batch brief"] == str(batch_driver.path(step.repo, world(step)["batch"])), (step.text, found)
    elif (k1, k2) == ("scenario", "failure"):
        test = _test(step, n1)
        assert found["scenario"] == [test], (step.text, found)
        assert found["failure"] == ["FAILED %s - broken" % test], (step.text, found)
    else:
        return False


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1 with ... the refused finish r4 and the batch brief b2`: the route returned one
    repair of the task, made by the scenario's own line, with its branch, the refused finishes and the brief, and the
    file the refusal names, or, of a breaking scenario, no file: its scenario's test only as a scenario."""
    if not mine(step):
        return False
    found = _repair(step)
    assert found["branch"] and found["refused finish"] and found["batch brief"], (step.text, found)
    if _group(step) in BROKEN:
        assert found["file"] == [] and found["scenario"] and found["failure"], (step.text, found)
    else:
        kind, named = NAMED.get(_group(step), FILE).split(":", 1)
        assert found["file"] == ([] if kind in ("rule", "failure") else [named]), (step.text, found)
        assert found["scenario"] == [] and found["failure"] == ([named] if kind == "failure" else []), (step.text, found)
