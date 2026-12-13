"""The two routers of a batch held to one next request (i1473, decision 0193): over one table of fixture batch states,
`work batch next`'s poll (batch_next) and `work batch route`'s decisions (batch_route's `taken`, each one's `decide`)
for the node run that leaves the batch in that state ask for the same: the operation that answers the instruction, and
every thing the step names (tasks, batch brief, files, branch, kept change, scenarios, review findings).
A row with `instead` is a difference the lines make on purpose, its `lines` the ones that make it; no other is allowed.
A state where the routers differ and no line says why is a defect to report: it gets no row, and no `instead`, here."""
from dataclasses import dataclass, field
from types import SimpleNamespace

import backlog_items
import batch_broken
import batch_commits
import batch_corrections
import batch_findings
import batch_fix
import batch_git
import batch_merge
import batch_next
import batch_plan
import batch_queries
import batch_refusals
import batch_route
import batch_route_build
import batch_route_conclude  # noqa: F401  registers its decisions, as batch_route does
import batch_route_review
import batch_tasks
import pytest
from batch_findings import Finding
from batch_plan import Batch, Task

# The operation the route asks for where the poll says the instruction; `stop` is answered by the run's end.
ANSWERS = {"prepare task": "batches.resume", "build task": "implementers.build", "finish task": "batches.finish",
           "submit batch": "batches.submit", "review change": "batches.brief",
           "fix finding": "implementers.correct", "fix task": "implementers.repair",
           "look at failure": "implementers.repair", "park item": "batches.park",
           "abandon batch": "batches.abandon", "stop": None}
CHANGE = "https://x/pull/1"
SIDE = 'def5678 "from a side branch"'
BROKE = ["q/test_q.py::test_one"]


@dataclass
class State:
    """A batch as both routers read it: its tasks t1.. with their statuses, of the items b1.. unless `items` says."""
    tasks: str = ""
    status: str = "building"
    items: tuple = ()
    parked: tuple = ()              # the items that are `needs-input`
    nothing: tuple = ()             # the items that hold no requirement and no chore
    built: tuple = ()               # the items a kept change on their task's branch cites
    amended: tuple = ()             # the items an amendment on their task's branch cites
    findings: tuple = ()            # (finding, item): the open `fix now` findings, a parked item's too
    corrected: tuple = ()           # the findings among them a kept change cites
    under_way: tuple = ()           # the findings among them with a correction kept
    clash: tuple = ()               # (earlier branch, later branch) that conflict on src/a.py
    own: tuple = ()                 # the branches with a kept change of their own that cites no item
    side: tuple = ()                # the branches holding one that no task has of its own
    merged: dict = field(default_factory=dict)      # task -> the task whose branch its line merges
    failed: tuple = ()              # the tests the last submit's run failed
    broke: tuple = ()               # the items whose scenarios they are
    alone: tuple = ()               # the tasks in whose own workspaces they fail, of no item's
    fixed: bool = False             # whether a fix came after that submit
    submits: int = 0                # the batch's refused submits in a row

    def batch(self):
        items = self.items or ["b%d" % k for k, _ in enumerate(self.tasks.split(), 1)]
        tasks = [Task("t%d" % k, item, status, "batch-1-t%d" % k)
                 for k, (item, status) in enumerate(zip(items, self.tasks.split(), strict=True), 1)]
        return Batch("batch-1", "batch/x/batch-1", self.status, "main", "abc", "batch-1", CHANGE, tasks)


@dataclass
class Row:
    """`says` the poll's instruction, `node` and `outcome` (and `reason`) the node run that leaves the batch so,
    `lines` the transition lines that answer; `task` the task the node run is about."""
    says: str
    node: str
    outcome: str
    lines: str
    state: State
    reason: str = None
    task: str = None
    instead: object = None          # on purpose: the route's own answer, its requests or its end


def own_change(branch):      # the kept change that cites no item on the branch's own line, as git names it
    return 'abc000%s "its own"' % branch[-1]


def repaired(task, branch, kept):
    return ("implementers.repair", {"task": task, "file": [], "branch": branch, "kept change": kept})


def parked(item):
    return ("batches.park", {"item": item})


CLASH, BARE, BREAKING = batch_route_review.CONFLICTING, batch_route_review.UNCITED, batch_route_review.BREAKING
RUN, SUBMIT, RESUME = "batches.run", "batches.submit", "batches.resume"
LATER = ("batch-1-t1", "batch-1-t2")        # t2's branch conflicts with t1's

ROWS = {
    "entry, tasks pending": Row("prepare task", RUN, None, "r325", State("pending pending")),
    "resumed, tasks running": Row("build task", RESUME, "done", "r398", State("running done running")),
    "resumed, the pending of a parked item left": Row("build task", RESUME, "done", "r398",
                                                      State("pending running", parked=("b1",))),
    "resumed, a running task built": Row("finish task", RESUME, "done", "r397", State("running done", built=("b1",))),
    "resumed, a running task amended alone": Row("build task", RESUME, "done", "r396",
                                                 State("running done", amended=("b1",))),
    "built": Row("finish task", "implementers.build", "done", "r264", State("running done", built=("b1",)), task="t1"),
    "resumed, nothing to build": Row("finish task", RESUME, "done", "r370", State("running done", nothing=("b1",))),
    "resumed, all done": Row("submit batch", RESUME, "done", "r411", State("done done")),
    "resumed, all done, findings to fix": Row("fix finding", RESUME, "done", "r412",
                                              State("done done done", findings=(("f1", "b1"), ("f2", "b2"), ("f3", "b3")),
                                                    corrected=("f2",))),
    "resumed, all done, every finding corrected": Row("submit batch", RESUME, "done", "r411",
                                                      State("done done", findings=(("f1", "b1"),), corrected=("f1",))),
    "resumed, all done, a parked item's finding open": Row("submit batch", RESUME, "done", "r411", State(
        "done pending", parked=("b2",), findings=(("f1", "b2"),))),
    "the last task finished": Row("submit batch", "batches.finish", "done", "r400", State("done done"), task="t2"),
    "the last task finished, findings to fix": Row("fix finding", "batches.finish", "done", "r402", State(
        "done done", findings=(("f1", "b1"), ("f2", "b2"))), task="t2"),
    "the last task finished, all corrected": Row("submit batch", "batches.finish", "done", "r400", State(
        "done done", findings=(("f1", "b1"),), corrected=("f1",)), task="t2"),
    "parked, the others done": Row("submit batch", "batches.park", "done", "r401", State("done pending", parked=("b2",))),
    "parked, the others done, findings to fix": Row("fix finding", "batches.park", "done", "r403", State(
        "done done pending", parked=("b3",), findings=(("f1", "b1"), ("f2", "b2")), corrected=("f1",))),
    "corrected": Row("submit batch", "implementers.correct", "done", "r269",
                     State("done done", findings=(("f1", "b1"),), corrected=("f1",))),
    "resumed, fixed": Row("submit batch", RESUME, "done", "r411", State("done done", failed=BROKE, fixed=True, submits=1)),
    "entry, in review": Row("review change", RUN, None, "r326", State("done", "in-review")),
    "submitted": Row("review change", SUBMIT, "done", "r284", State("done", "in-review")),
    "concluded, findings to fix": Row("fix finding", "reviews.conclude", "done", "r312",
                                      State("done done done", findings=(("f1", "b1"), ("f2", "b2"), ("f3", "b3")),
                                            corrected=("f2",))),
    "a build refused with a question": Row("park item", "implementers.build", "refused", "r330",
                                           State("failed done"), "open question", "t1"),
    "every item parked": Row("abandon batch", "batches.park", "done", "r271",
                             State("pending pending", parked=("b1", "b2"))),
    "entry, awaiting merge": Row("stop", RUN, None, "r354", State("done", "awaiting-merge")),
    "concluded, nothing to fix": Row("stop", "reviews.conclude", "done", "r287", State("done", "awaiting-merge")),
    "abandoned": Row("stop", "batches.abandon", "done", "r337", State("pending", "abandoned", parked=("b1",))),
    "two branches conflict": Row("fix task", SUBMIT, "refused", "r341",
                                 State("done done done", items=("b1", "b2", "b2"), clash=LATER, submits=2), CLASH),
    "kept changes of their own uncited": Row("fix task", SUBMIT, "refused", "r342",
                                             State("done done done", own=("batch-1-t1", "batch-1-t3"),
                                                   merged={"t2": "t1"}, submits=2), BARE),
    "an item's scenario broke": Row("fix task", SUBMIT, "refused", "r344",
                                    State("done done", failed=BROKE, broke=("b2",), submits=1), BREAKING),
    "of no item, one task's": Row("look at failure", SUBMIT, "refused", "r460",
                                  State("done done", failed=BROKE, alone=("t1",), submits=1), BREAKING),
    "of no item, no task's own": Row("look at failure", SUBMIT, "refused", "r461",
                                     State("done done", failed=BROKE, submits=1), BREAKING),

    # On purpose: a correction under way is not asked for again (r402, r403), the poll knows of none.
    "parked, a correction under way": Row("fix finding", "batches.park", "done", "", State(
        "done pending", parked=("b2",), findings=(("f1", "b1"),), under_way=("f1",)), instead=[]),
    "finished, one correction of two under way": Row("fix finding", "batches.finish", "done", "r402", State(
        "done done", findings=(("f1", "b1"), ("f2", "b2")), under_way=("f1",)), task="t2",
        instead=[("implementers.correct", {"review finding": "f2"})]),
    "parked, one correction of two under way": Row("fix finding", "batches.park", "done", "r403", State(
        "done done pending", parked=("b3",), findings=(("f1", "b1"), ("f2", "b2")), under_way=("f2",)),
        instead=[("implementers.correct", {"review finding": "f1"})]),
    # On purpose: a third refused submit in a row parks (r343, r339, r351), the poll counts no refusal.
    "conflict, third refusal": Row("fix task", SUBMIT, "refused", "r343",
                                   State("done done", clash=LATER, submits=3), CLASH, instead=[parked("b2")]),
    "own uncited, third refusal": Row("fix task", SUBMIT, "refused", "r339",
                                      State("done done", own=("batch-1-t1",), submits=3), BARE,
                                      instead=[parked("b1")]),
    "side uncited, third refusal": Row("submit batch", SUBMIT, "refused", "r351",
                                       State("done done", side=("batch-1-t2",), submits=3), BARE,
                                       instead=[parked("b2")]),
    # On purpose: a second refusal for a breaking scenario of no item ends the run (r373).
    "of no item, second refusal": Row("look at failure", SUBMIT, "refused", "r373",
                                      State("done done", failed=BROKE, submits=2), BREAKING,
                                      instead={"outcome": "refused", "reason": BREAKING,
                                               "names": ["scenario:%s" % BROKE[0]]}),
    # On purpose: a kept change no task has of its own is repaired (r359, r360), which the poll does not name.
    "side uncited": Row("submit batch", SUBMIT, "refused", "r359 r360",
                        State("done done", side=("batch-1-t1", "batch-1-t2"), merged={"t2": "t1"}, submits=1), BARE,
                        instead=[repaired("t2", "batch-1-t1", "def5678"), repaired("t1", "batch-1-t1", "def5678")]),
}


def stand(monkeypatch, root, state):
    """The state patched below the queries both routers read it through, so each runs its own."""
    b = state.batch()

    def bare(_root, _since, branch, _names, own=False):
        merged = "batch-1-%s" % state.merged.get(branch.rpartition("-")[2])
        return [own_change(x) for x in ([branch] if own else [branch, merged]) if x in state.own] + (
            [SIDE] if branch in state.side and not own else [])
    batch_git.git(root, "init", "-q")
    batch_corrections.claim(root, b.name, state.under_way)
    for module, name, stood in (
            (batch_plan, "find", lambda _root, _name: b),
            (backlog_items, "find", lambda _root, item: SimpleNamespace(
                status="needs-input" if item in state.parked else "in-batch")),
            (batch_tasks, "lines_commit", lambda *_: "abc"),
            (batch_tasks, "citable", lambda *_: []),
            (batch_queries, "nothing_to_build", lambda _root, task: task.item in state.nothing),
            (batch_queries, "cites", lambda _root, _since, _branch, item: item in state.built),
            (batch_queries, "amended", lambda _root, _batch, task: task.item in state.amended),
            (batch_queries, "merged_task", lambda _root, _batch, task, held: next(
                (t for t in held if t.task == state.merged.get(task.task)), None)),
            (batch_findings, "reviews", lambda *_: [SimpleNamespace(earlier={}, findings=[
                Finding(fid, "Important", "fix now", "a finding", item, "src/a.py", "body")
                for fid, item in state.findings])]),
            (batch_fix, "for_finding", lambda *_: {fid: [SIDE] for fid in state.corrected}),
            (batch_merge, "clashes", lambda _root, ours, theirs: ["src/a.py"] if (ours, theirs) == state.clash else []),
            (batch_commits, "uncited", bare),
            (batch_broken, "failed", lambda *_: list(state.failed)),
            (batch_broken, "fixed", lambda *_: state.fixed),
            (batch_broken, "tasks_of", lambda _root, _batch, held: [t for t in held if t.item in state.broke]),
            (batch_broken, "alone", lambda *_: dict.fromkeys(state.alone, state.failed)),
            (batch_refusals, "kept", lambda *_: {"reason": "why" if state.submits else None,
                                                 "count": state.submits})):
        monkeypatch.setattr(module, name, stood)
    return b


def routed(root, b, row):
    """(the requests, the end, the lines that made them) of the row's node run."""
    task = next((t for t in b.tasks if t.task == row.task), None)
    reasons = [row.reason] if row.reason else []
    run = batch_route_build.Run(root, b, task, task.item if task else None, reasons=reasons, text="Which one?")
    requests, end, lines = [], None, []
    for decision in batch_route.taken(row.node, row.outcome, reasons):
        found = decision.decide(run)
        if found:
            lines.append(decision.line.split("#")[1])
        if isinstance(found, dict):
            end = found["ends"]
        else:
            requests += found or []
    return requests, end, lines


def asked(step):
    """What the poll's step asks for, a request for each thing it is about, in the words of the route's requests."""
    says, tasks = step["instruction"], step["tasks"]
    if says == "build task":
        things = [{"task": t["task"], "item": t["item"], "branch": t["branch"], "batch brief": step["batch brief"]}
                  for t in tasks]
    elif says == "finish task":
        things = [{"task": t["task"], "item": t["item"]} for t in tasks]
    elif says == "park item":
        things = [{"item": t["item"]} for t in tasks]
    elif says == "fix finding":
        things = [{"review finding": f["finding"], "item": f["item"]} for f in step["findings to fix"]]
    elif says == "look at failure":
        things = [{"scenario": step["failed tests"]}]
    elif says == "fix task":
        things = [dict({"task": t["task"], "item": t["item"], "branch": step["merge branch"] or t["branch"]},
                       **_fixes(step, t)) for t in tasks]
    else:
        things = [{}] if ANSWERS[says] else []
    return [(ANSWERS[says], dict(t, batch=step["batch"])) for t in things]


def _fixes(step, task):
    """What a `fix task` step names for its task: the conflicting files, its kept change, or the failed tests."""
    if step["files"]:
        return {"file": step["files"]}
    if "kept change" in task:
        return {"file": [], "kept change": task["kept change"].split()[0]}
    return {"scenario": step["failed tests"]}


def held(requests, expected):
    """Each request as (operation, its things), only the things the expected one at its place names."""
    names = [set(things) for _, things in expected] + [set()] * len(requests)
    return [(r["operation"], {k: r.get(k) for k in keys}) for r, keys in zip(requests, names, strict=False)]


@pytest.mark.parametrize("row", ROWS.values(), ids=ROWS)
def test_the_poll_and_the_route_ask_for_the_same(monkeypatch, tmp_path, row):
    b = stand(monkeypatch, tmp_path, row.state)
    step = batch_next.poll(tmp_path, b.name)
    assert step["instruction"] == row.says
    requests, end, lines = routed(tmp_path, b, row)
    assert lines == row.lines.split()
    expected = asked(step)
    if row.instead is None:
        assert held(requests, expected) == expected
        assert bool(end) == (row.says == "stop")
    elif isinstance(row.instead, dict):
        assert (requests, end) == ([], row.instead)
    else:
        assert held(requests, row.instead) == row.instead and end is None
        assert held(requests, expected) != expected      # no longer a difference: the row is an ordinary one


def test_every_instruction_of_the_poll_is_answered():
    assert set(ANSWERS) == set(batch_next.INSTRUCTIONS) == {r.says for r in ROWS.values() if r.instead is None}


def test_only_the_lines_that_differ_on_purpose_have_a_row_of_their_own():
    assert {line for r in ROWS.values() if r.instead is not None for line in r.lines.split()} == {
        "r343", "r339", "r351", "r373", "r359", "r360", "r402", "r403"}
