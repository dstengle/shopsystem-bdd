"""Handlers of batches' fanned-out transition lines r312, r395, r402 and r403 (i1342, i1483, i1486, decision 0193):
every open `fix now` finding no commit cites corrected once its review is concluded, or its batch resumed with every
task done, a task finished or an item parked (batches_handlers_corrections' When).
batches_handlers_driven_review's When leaves the batch as the reply does and routes the conclusion or the resume (`work
batch route --from reviews.conclude` or `batches.resume`, `--outcome done`), its response kept in that module's world;
here the Thens reading the route's requests, corrections alone (`implementers.correct`, each of the scenario's line, its
review finding on the batch's item, with the item's task branch) and how batch.js dispatches one agent for each. A
refused submit's repairs: batches_handlers_route_review."""
import sys

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g312", "g395", "g402", "g403"}
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _fans_out(call, over):
    """Whether batch.js's function `call` is the loop's dispatch of its step and runs one agent for each of `over`
    side by side."""
    source = WORKFLOW.read_text(encoding="utf-8")
    body = source.split("async function %s(step)" % call, 1)[-1].split("\n}\n", 1)[0]
    loop = any("await %s(step" % call in line for line in source.splitlines() if "step.instruction ===" in line)
    return loop and "parallel(" in body and over in body


def _correcting(step):
    """The review findings the route's requests correct, each of the scenario's line, on the batch's item and its
    task's branch; the route requests nothing else, no submit of the batch (r395)."""
    found = step.context.get("driven_review", {}).get("routed")
    assert found is not None, step.text
    held = [r for r in found["requests"] if r["operation"] == "implementers.correct"]
    line = "batches#r%s" % next(t for t in _scenario(step).tags if t in GROUPS)[1:]
    assert held and held == found["requests"] and all(r["lines"] == [line] for r in held), (step.text, found)
    named = [n for n in step.context["given"].get("item", {}) if n in step.context.get("items", {})]
    item = B.ident(named[0] if named else T.OWN_IN)
    branch = "%s-%s" % (T.batch_name(step, next(iter(step.context["given"]["batch"]))), item)
    assert all(r["item"] == item and r["branch"] == branch for r in held), (step.text, held)
    return [r["review finding"] for r in held]


def _fid(step, name):
    """The reviewer's `f<k>` of the scenario's k-th review finding, as batches_handlers_driven_review writes them."""
    return "f%d" % (T.named(step, "review finding").index(name) + 1)


@first("ThenDoes", "correct")
def corrects(step):
    """`the driver corrects the review finding r4`: the route requested a correction of every open `fix now` finding
    no commit cites yet, the finding among them; batch.js dispatches an implementer for each of a step's findings."""
    if not mine(step):
        return False
    assert _fid(step, step.names[-1]) in _correcting(step), step.text
    assert _fans_out("fix", "step['findings to fix']"), (step.text, "batch.js does not correct every finding")


@first("ThenDoesNot", "correct")
def corrects_not(step):
    """`the driver does not correct the review finding r6`: a finding already corrected is not among the route's."""
    if not mine(step):
        return False
    assert _fid(step, step.names[-1]) not in _correcting(step), step.text
