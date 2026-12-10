"""Handlers of batches' fanned-out transition line r312 (i1342): every open `fix now` finding corrected once its review
is concluded. batches_handlers_driven_review's When leaves the batch as the reply does and runs `work batch advance
--json`, its step kept in that module's world; here the Thens reading the step's fan-out (`findings to fix` of `fix
finding`) and how batch.js dispatches one agent for each. A refused submit's repairs: batches_handlers_route_review."""
import sys

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g312"}
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _step(step):
    found = step.context.get("driven_review", {}).get("step")
    assert found is not None, step.text
    return found


def _fans_out(call, over):
    """Whether batch.js's function `call` is the loop's dispatch of its step and runs one agent for each of `over`
    side by side."""
    source = WORKFLOW.read_text(encoding="utf-8")
    body = source.split("async function %s(step)" % call, 1)[-1].split("\n}\n", 1)[0]
    loop = any("await %s(step" % call in line for line in source.splitlines() if "step.instruction ===" in line)
    return loop and "parallel(" in body and over in body


def _correcting(step):
    """The ids of the findings the step's `fix finding` corrects (`findings to fix`), each on the batch's item."""
    found = _step(step)
    assert found["instruction"] == "fix finding", (step.text, found)
    named = [n for n in step.context["given"].get("item", {}) if n in step.context.get("items", {})]
    item = B.ident(named[0] if named else T.OWN_IN)
    assert all(f["item"] == item for f in found["findings to fix"]), (step.text, found)
    return [f["finding"] for f in found["findings to fix"]]


def _fid(step, name):
    """The reviewer's `f<k>` of the scenario's k-th review finding, as batches_handlers_driven_review writes them."""
    return "f%d" % (T.named(step, "review finding").index(name) + 1)


@first("ThenDoes", "correct")
def corrects(step):
    """`the driver corrects the review finding r4`: the advance returned `fix finding` fanned out over every open
    `fix now` finding no commit cites yet (`findings to fix`), the finding among them, which batch.js dispatches to an
    implementer for each as a correction."""
    if not mine(step):
        return False
    assert _fid(step, step.names[-1]) in _correcting(step), (step.text, _step(step))
    assert _fans_out("fix", "step['findings to fix']"), (step.text, "batch.js does not correct every finding")


@first("ThenDoesNot", "correct")
def corrects_not(step):
    """`the driver does not correct the review finding r6`: a finding already corrected is not among the step's."""
    if not mine(step):
        return False
    assert _fid(step, step.names[-1]) not in _correcting(step), (step.text, _step(step))
