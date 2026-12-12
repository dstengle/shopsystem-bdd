"""Handlers of the corrections under way of a batch's review findings (r399, r402-r404, i1486, decision 0193) and of a
resumed batch's corrections (r412, i1490), first in their keys' chains. Over batches_handlers_driven_review's world the
batch is reviewed and its review concluded with an open `fix now` finding on the scenario's item, every task done.
r402, r403 and r412: the When is the finish of a task, the park of another item (`work batch park`) or the resume of the
batch (`work batch resume`), done, routed by `work batch route --from batches.finish`, `batches.park` or
`batches.resume`, the route kept in that module's world, where batches_handlers_driven_fans' Then reads its corrections.
r404: the When routes the conclusion, which requests the correction; r399: the Given's correction is kept the same way
and the When is `work batch resume`. Their Thens read batch_corrections' `kept`, as the route reads it."""
import json
import sys
from pathlib import Path

import batch_corrections

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
GROUPS = {"g399", "g402", "g403", "g404", "g412"}
RECORDED = (("GivenK", "correction"), ("GivenK", "review"), ("GivenK", "review finding"), ("GivenK", "pull request"),
            ("GivenK_A", "review finding"), ("GivenDoes", "hold"), ("GivenDoes", "holds"), ("GivenDoes", "has"),
            ("GivenDoes", "on"), ("GivenDoes", "for"), ("GivenDoes", "cite"))
KEEPING = ("keep", "write", "commit", "post")      # the adapter's terms of keep
QUESTION = "Which of the two readings does the item mean?"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def review():
    """batches_handlers_driven_review: the module whose world leaves the batch reviewed."""
    return next(m for m in list(sys.modules.values())
                if (getattr(m, "__file__", None) or "").endswith("/batches_handlers_driven_review.py"))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def recorded(step):
    """The review, its finding on the proposed change, open and to fix now, the item it cites, and the correction
    there is or is not for it: what `concluded` makes of the batch."""
    return None if mine(step) else False


for _key in RECORDED:
    first(*_key)(recorded)


@first("GivenDoes", "finish")
@first("GivenDoes", "park")
@first("GivenDoes", "resume")
def given_request(step):
    """`the driver finishes the task t1`, `the driver parks the item i2`, `the batches service resumes the batch b1`:
    the request the When's reply is on."""
    if not mine(step):
        return False
    review().world(step)["request"] = (step.term, step.names[-1])
    return None


def concluded(step):
    """The batch's name, its review concluded with the scenario's finding open, and the conclusion's reply."""
    made = review()
    step.context.setdefault("given", {}).setdefault("batch", {}).setdefault("b1", {})
    made._shape(step)
    batch = made._batch(step)
    made._reviewed(step, batch, findings=True)
    reply = T.outside(step) / "concluded.json"
    reply.write_text(made._run(step, "reviewed", batch, "--json").stdout, encoding="utf-8")
    assert batch_corrections.kept(step.repo, batch) == [], step.text
    return batch, reply


def _route(step, batch, *words):
    return json.loads(review()._run(step, "route", batch, *words, "--outcome", "done", "--json").stdout)["content"]


@first("WhenHappens", "complete")
def completes(step):
    """`the batches service completes the request to finish the task t1` (to park the item i2, to resume the batch
    b1): the node run routed."""
    if not mine(step):
        return False
    world = review().world(step)
    request, named = world["request"]
    batch, _ = concluded(step)
    if request == "park":
        review()._run(step, "park", batch, B.ident(named), "--question", QUESTION)
        about = ["--item", B.ident(named)]
    elif request == "resume":
        reply = T.outside(step) / "resumed.json"
        reply.write_text(review()._run(step, "resume", batch, "--json").stdout, encoding="utf-8")
        about = ["--reply", str(reply)]
    else:
        about = ["--task", T.task_id(step, named)]
    world["routed"] = _route(step, batch, "--from", "batches.%s" % request, *about)
    return None


def _corrected(step):
    """The conclusion routed, which requests the finding's correction: the batch's name."""
    batch, reply = concluded(step)
    found = _route(step, batch, "--from", "reviews.conclude", "--reply", str(reply))
    assert [r["review finding"] for r in found["requests"]] == ["f1"], (step.text, found)
    return batch


@first("WhenRequests", "implementers.correct")
def corrects(step):
    """`the driver corrects the review finding r1`: the correction requested of an implementer."""
    if not mine(step):
        return False
    _corrected(step)
    return None


@first("WhenRuns", "`work batch resume`")
def resumes(step):
    """`the driver resumes the batch b1`: `work batch resume` of a batch with the Given's correction kept."""
    if not mine(step):
        return False
    batch = _corrected(step)
    assert batch_corrections.kept(step.repo, batch) == ["f1"], (step.text, "the Given's correction is not kept")
    review()._run(step, "resume", batch)
    return None


def _kept(step):
    return batch_corrections.kept(step.repo, review()._batch(step))


def keeps(step):
    """`the batches service keeps the correction c1`, `the correction c1 is for the review finding r1`: the one
    correction kept is the finding's, the reviewer's first."""
    if not mine(step):
        return False
    assert _kept(step) == ["f1"], (step.text, _kept(step))
    return None


def keeps_not(step):
    """`the batches service does not keep the correction c1`: the resumed batch has no correction kept."""
    if not mine(step):
        return False
    assert _kept(step) == [], (step.text, _kept(step))
    return None


first("ThenDoes", "for")(keeps)
for _verb in KEEPING:
    first("ThenDoes", _verb)(keeps)
    first("ThenDoesNot", _verb)(keeps_not)
