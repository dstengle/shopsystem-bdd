"""Handlers of batches' task whose own kept change cites no item of its batch (r347, r348, i1394), each taking only a
step of a scenario of its group (`mine`), first in its key's chain: once batches_world's batch is made, the running
task's branch is given one more commit after the world's whose message has no `Item:` line, its short sha kept as the
kept change's. g347's When is batches_handlers_parked's `work batch done` and its Then reads the kept change's short
sha in what it printed. g348's When keeps the task's refusals in a row with the `kept change citing no item` reason
(batch_refusals), as `work batch done` keeps them, then runs `work batch route <batch> --from batches.finish --outcome
refused --reply <file> --task <task> --json`, its reply a refused envelope naming the reason alone; the Then reads one
repair of the task, made by r348's line, with the kept change the route found on the task's branch and its branch."""
import json
import sys
from pathlib import Path

import batch_refusals

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"r347", "r348", "r510"}
UNCITED = "kept change citing no item"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("own uncited", {"kept": [], "refused": [], "sha": {}})


@first("GivenK", "refused finish")
def introduced(step):
    """`a refused finish r2`: made by the When's refusal, which the task's `has` counts."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def task_has(step):
    """`the task t1 has the kept change k1`: a commit on the task's own branch (`_adding`); `the task t1 has the
    refused finish r2`: one more refusal in a row of the task's finish."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("task", "commit"):
        world(step)["kept"].append(n2)
    elif (k1, k2) == ("task", "refused finish"):
        world(step)["refused"].append(n2)
    else:
        return False


@first("GivenDoes", "cite")
def cites_none(step):
    """`the kept change k1 cites no item in the batch b1`: its commit's message has no `Item:` line."""
    if not mine(step):
        return False
    if not step.nps[0].startswith("no item in the batch"):
        return False


@first("GivenDoes", "finish")
def finishing(step):
    """`the driver finishes the task t1`: the request the When's refusal is on, the node batches.finish."""
    if not mine(step):
        return False


def _adding(step, name):
    """Once the batch is made: a commit citing no item on the running task's branch, one for each kept change."""
    kept = step.context.get("own uncited", {}).get("kept")
    if not kept:
        return
    n = T.batch_name(step, name)
    for found in step.context["given"]["task"].values():
        if found["batch"] != name:
            continue
        b = B.ident(found["item"])
        tree = T.outside(step) / ("uncited-%s" % b)
        T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
        for k in kept:
            (tree / ("%s.txt" % k)).write_text("a change citing no item\n")
            T.git(step, "add", "%s.txt" % k, cwd=tree)
            T.git(step, "commit", "-q", "-m", "a change citing no item", cwd=tree)
            sha = T.git(step, "rev-parse", "--short", "HEAD", cwd=tree).strip()
            world(step)["sha"][k] = sha
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_adding)


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to finish the task t1 with the `kept change citing no item` reason`:
    the task's refusals in a row kept with the reason, then `work batch route` of the refused finish."""
    if not mine(step):
        return False
    reason = step.nps[-1].strip("`") if step.nps else step.text.split("`")[1]
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    task = T.task_id(step, step.names[0])
    for _ in world(step)["refused"] or [None]:
        batch_refusals.count(step.repo, "%s-%s" % (batch, task), reason)
    envelope = T.outside(step) / "finish-refused.json"
    envelope.write_text(json.dumps({"outcome": "refused", "errors": [{"reason": reason}]}))
    done = T.run_batch(step, "route", batch, "--from", "batches.finish", "--outcome", "refused", "--reply",
                       str(envelope), "--task", task, "--json")
    world(step).update(response=json.loads(done.stdout), batch=batch, task=task)


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1 with the kept change k1`: the route returned one repair of the task, made by
    r348's line, with the kept change's short sha and the task's branch, and no other request."""
    if not mine(step):
        return False
    w = world(step)
    found = w["response"]
    assert found["outcome"] == "returned", (step.text, found)
    requests = found["content"]["requests"]
    assert [(r["operation"], r["task"], r["lines"]) for r in requests] == [
        ("implementers.repair", T.task_id(step, step.names[0]), ["batches#r348"])], (step.text, found)
    kept = w["sha"][step.names[-1]]
    assert requests[0]["kept change"] == kept, (step.text, kept, found)
    assert requests[0]["branch"].endswith("-%s" % B.ident(step.context["given"]["task"][step.names[0]]["item"])), (
        step.text, found)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the kept change k1`: refused, its short sha in what `work batch done` printed."""
    if not mine(step):
        return False
    kind, name = parts(step)[-1]
    if kind != "commit":
        return False
    done, said = step.context["result"], world(step)["sha"][name]
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)
