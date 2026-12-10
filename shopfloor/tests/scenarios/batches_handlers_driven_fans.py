"""Handlers of batches' fanned-out transition lines (r310, r312, i1342): every task whose workspace holds a kept change
citing no item repaired when the submit is refused, and every open `fix now` finding corrected once its review is
concluded. batches_handlers_driven_review's When leaves the batch as the reply does and runs `work batch advance
--json`, its step kept in that module's world; here the Given that keeps a task's workspace clear of the kept change
(its task made one of another item, whose branch's kept changes cite it) and the Thens reading the step's fan-out
(`tasks` of `fix task`, each with its `kept change`; `findings to fix` of `fix finding`) and how batch.js dispatches
one agent for each."""
import re
import sys

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g310", "g312"}
OTHER = "i94"                # r310's item whose task's workspace holds no kept change citing no item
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


def _of_workspace(step, workspace):
    """The task the scenario gives the workspace `workspace` (`the task t4 has the workspace w4`)."""
    texts = " ".join(W.scenario_texts(step))
    return next(m.group(1) for m in re.finditer(r"the task (\w+) has the workspace (\w+)", texts)
                if m.group(2) == workspace)


@first("GivenDoesNot", "holds")
def given_unheld(step):
    """`the workspace w4 does not hold the kept change k1`: the workspace's task made one of `OTHER`, whose branch holds
    only kept changes that cite it; the world's own in-batch item `OWN_IN`, first, kept for the other tasks and the
    kept change citing no item."""
    if not mine(step):
        return False
    items = step.context.setdefault("given", {}).setdefault("item", {})
    for name, title in ((T.OWN_IN, "an item the world builds"), (OTHER, "an item whose kept changes cite it")):
        B.write_item(step, name, title=title, status="in-batch")
        items.setdefault(name, {})
    T.given(step, "task", _of_workspace(step, parts(step)[0][1]))["item"] = OTHER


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


def _repaired(step):
    """The ids of the tasks the step's `fix task` repairs, each with its kept change named in the refusal (r310)."""
    found, refusal = _step(step), step.context.get("driven_review", {}).get("refusal", "")
    assert "cites no item" in refusal, (step.text, refusal)
    assert found["instruction"] == "fix task" and found["kept change"], (step.text, found)
    for task in found["tasks"]:
        assert task["kept change"][:7] in refusal, (step.text, found, refusal)
    return [t["task"] for t in found["tasks"]]


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t2`: the submit refused naming the kept change that cites no item, the advance
    returned `fix task` fanned out over every task whose workspace holds one (`tasks`, each with its `kept change`),
    which batch.js dispatches to each task's implementer."""
    if not mine(step):
        return False
    assert T.task_id(step, step.names[-1]) in _repaired(step), (step.text, _step(step))
    assert _fans_out("settle", "step.tasks"), (step.text, "batch.js does not repair every task of the step")


@first("ThenDoesNot", "repair")
def repairs_not(step):
    """`the driver does not repair the task t4`: the task whose workspace holds no such kept change is not among the
    step's tasks."""
    if not mine(step):
        return False
    assert T.task_id(step, step.names[-1]) not in _repaired(step), (step.text, _step(step))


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
