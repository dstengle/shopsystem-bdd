"""Handlers of batches' lines of a task's refused finishes in a row (r290, i1330): the item of a task whose finish is
refused a third time in a row parked, naming the reason (the repair at most twice: batches_handlers_route_repair).
Each `the task t1 has the refused finish r2` is one refusal in a row of the task's finish, the last of them the When's:
batches_handlers_driven's When runs `work batch done --json` once for each over its batch whose tests fail (one
reason), then routes the last refusal (`work batch route --from batches.finish --outcome refused`). Here the park the
route requests and the reason its question names."""
import sys

import batch_refusals

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g290"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driven", {})       # batches_handlers_driven's, whose When reads it


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused finish")
@first("GivenK", "reason")
def introduced(step):
    """`a refused finish r2`, `a reason r2`: made by the When's refusals, which the task's `has` counts."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the refused finish r2`: one more refusal in a row of the task's finish; `the refused finish r1
    has the reason r2`: the reason of the latest, the When's, which `work batch done` keeps (batch_refusals' `reason`)."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("task", "refused finish"):
        world(step).setdefault("refused finishes", []).append(n2)
        return None
    if (k1, k2) == ("refused finish", "reason"):
        world(step)["reason"] = n2
        return None
    return False


def _reason(step):
    """The reason of the task's refusals in a row, as `work batch done` kept it: one and the same each time."""
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    found = batch_refusals.kept(step.repo, "%s-%s" % (batch, T.task_id(step, "t1")))
    assert found["reason"] and found["count"] == len(world(step)["refused finishes"]), (step.text, found)
    return found["reason"]


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: at the task's third refused finish in a row the route requests the park of the
    item, by r290, and nothing else."""
    if not mine(step):
        return False
    found = world(step)["response"]
    assert found["outcome"] == "returned", (step.text, found)
    requested = found["content"]["requests"]
    assert [(r["operation"], r["item"], r["lines"]) for r in requested] == [
        ("batches.park", B.ident(step.names[-1]), ["batches#r290"])], (step.text, found)
    world(step)["park"] = requested[0]["question"]


@first("ThenDoes", "name")
def names(step):
    """`the driver names the reason r2`: the park's question names the reason of the refusals in a row and their
    count."""
    if not mine(step):
        return False
    reason, question = _reason(step), world(step).get("park", "")
    assert reason in question and " %d times in a row" % len(world(step)["refused finishes"]) in question, (
        step.text, reason, question)
