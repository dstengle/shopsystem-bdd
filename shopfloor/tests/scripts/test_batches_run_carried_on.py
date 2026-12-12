"""A batch that a run of batches.run's compiled graph left is carried on by the batch workflow (i1476, i1271 slice 5):
the graph is stopped at each node spec/adapters/graph.toml binds, refused, broken and killed, its driving run over, and
`work batch run` with its advance then takes or returns the right step, and the batch ends awaiting its merge, or
abandoned where every item is parked.

The graph and its fixture batch are batches_run_paths_testing's, its agents scripted. Of the advance, the poll, the
choice of the step, the counts of refusals and the driving run are real; the commands it takes are the same stubs the
graph ran (`commands`). A refused or broken graph's driving run is ended first, as the session ends it with `work batch
end`: its process is this test's, which still runs. A killed graph ran in a process of its own (`run_killed`), so the
run of the workflow takes the batch over with no end asked (batches r417). Last, batches really started are carried
on by the real commands from the worktree a killed implementer leaves.

Every node can stop in every way; how, where it is not plain:
- An agent is refused with a reason other than `open question`, which parks its item and stops nothing; an implementer
  can also reply failed (batches r356-r358, r372).
- finish and submit are refused for a reason no repair takes; submit also for a scenario of no item's that breaks
  twice in a row (r373), and conclude for a second reply outside the findings form (r380).
- A broken node ends its run refused, the route taking no `broken` outcome; a command's `bad usage` ends it broken.
- "after" is a node that did its work and stopped before the graph read of it. A refused command did none, and a
  stopped reviewer leaves nothing: the graph, not the agent, keeps its reply (so a reply kept is conclude's stop).
- batches.run, the graph's entry, is bound to nothing and runs nothing to stop."""
import json
import os
import signal
import subprocess
import sys
import tomllib
from types import SimpleNamespace

import batch_advance
import batch_driving
import batch_plan
import pytest
from backlog_chore import BREAKING
from backlog_items import find
from backlog_testing import git, work
from batch_findings import OUTSIDE
from batch_testing import commit_on
from batches_run_paths_stubs import NODES, Stop, carried_on, commands, steps
from batches_run_paths_testing import BATCH, World, compiled, left_at
from plumbing import layout, plugin_home
from plumbing.shop_files import Refused
from test_batch_tasks import build, resumed, started, tree  # noqa: F401  (the fixture)

COMMAND, AGENT = ("refused", "broken", "killed"), ("refused", "broken", "killed", "failed")
DONE = ("broken", "killed")       # the ways a command stops once it did its work
REFUSAL = (BREAKING, ["file:src/i2.txt"])
ASKED = {"i2": "Which reading is meant?"}
TO_REVIEW = ["submit batch", "review change"]      # the steps taken up to a brief written


def case(node, ways, taken, returned, after=False, name=None, task=None, nth=1, **world):
    """A case a way: the graph stopped at `node`, then the steps the workflow's run takes and the one it returns. A
    world is of two items unless it says another: the stop waits until the one that is not its task's is done."""
    said = name or ("%s after" % node if after else node)
    return [pytest.param(Stop(node, how, after, task, nth), world, taken, returned, id="%s-%s" % (said, how))
            for how in ways]


CASES = [
    *case("batches.resume", COMMAND, ["prepare task"], "build task", status="pending"),
    *case("batches.resume", DONE, [], "build task", after=True, status="pending"),
    *case("implementers.build", AGENT, [], "build task", task="t2"),
    *case("implementers.build", AGENT, ["finish task", *TO_REVIEW], "review change", after=True, task="t2"),
    *case("batches.finish", COMMAND, ["finish task", *TO_REVIEW], "review change", task="t2"),
    *case("batches.finish", DONE, TO_REVIEW, "review change", after=True, task="t2"),
    # the refusal the repair was asked for is the advance's again, returned for the task to be repaired
    *case("implementers.repair", AGENT, [], "finish task", task="t2", refusals={"t2": [REFUSAL] * 2}),
    *case("implementers.repair", AGENT, ["finish task", *TO_REVIEW], "review change", after=True, task="t2",
          refusals={"t2": [REFUSAL]}),
    *case("implementers.repair", AGENT, [], "fix task", name="repair of a conflict", task="t2", shared=True),
    *case("implementers.repair", AGENT, TO_REVIEW, "review change", name="repair of a conflict after", after=True,
          task="t2", shared=True),
    *case("batches.submit", (*COMMAND, "bad usage"), TO_REVIEW, "review change"),
    *case("batches.submit", DONE, ["review change"], "review change", after=True),
    *case("implementers.look at", AGENT, [], "look at failure", breaks=1),
    *case("implementers.look at", AGENT, TO_REVIEW, "review change", after=True, breaks=1),
    *case("batches.brief", COMMAND, ["review change"], "review change"),
    *case("batches.brief", DONE, [], "review change", after=True),
    *case("reviews.review", ("broken", "killed"), [], "review change"),
    *case("reviews.conclude", COMMAND, ["review change"], "stop"),
    *case("reviews.conclude", DONE, [], "stop", after=True),
    *case("implementers.correct", AGENT, [], "fix finding", rounds=[["i1"]]),
    *case("implementers.correct", AGENT, TO_REVIEW, "review change", after=True, rounds=[["i1"]]),
    *case("batches.park", COMMAND, [], "build task", task="t2", asks=ASKED),
    *case("batches.park", DONE, TO_REVIEW, "review change", after=True, task="t2", asks=ASKED),
    *case("batches.park", DONE, ["abandon batch"], "stop", name="park of the last item after", after=True,
          items=["i2"], asks=ASKED),
    *case("batches.abandon", COMMAND, ["abandon batch"], "stop", items=["i2"], asks=ASKED),
    *case("batches.abandon", DONE, [], "stop", after=True, items=["i2"], asks=ASKED),
]


@pytest.fixture(scope="module")
def source(tmp_path_factory):
    return compiled(tmp_path_factory.mktemp("compiled"))


@pytest.fixture(autouse=True)
def one_session(monkeypatch, tmp_path_factory):
    """One session, this process its own, with no transcript of a reviewer's, for the graph and the workflow alike."""
    monkeypatch.delenv(batch_driving.MARK, raising=False)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "one")
    monkeypatch.setenv("CLAUDE_PID", str(os.getpid()))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path_factory.getbasetemp() / "no-transcripts"))


def taken_over(source, world, monkeypatch):
    """The graph run until its stop, then the workflow's first run of its batch: refused while the graph's driving run
    still holds the batch, until that is ended; a killed graph's is lost, and the batch taken over with no end asked."""
    commands(world, monkeypatch)
    killed, asked = left_at(world, source), SimpleNamespace(root=world.root, batch=BATCH, json=True)
    held = batch_driving.holder(world.root, BATCH)
    assert held["by"] == batch_driving.GRAPH_RUNNER and (held["process"]["id"] != os.getpid()) == killed
    if not killed:
        if world.batch().status in batch_driving.DRIVEN:
            with pytest.raises(Refused) as refused:
                batch_advance.cmd_run(asked)
            assert refused.value.names == ["driving run:%s" % held["name"]]
        batch_driving.end(world.root, held["name"])
    found = batch_advance.cmd_run(asked)
    if "driving run" in found.content:
        assert [r["status"] for r in batch_driving.kept(world.root, BATCH)] == ["ended", "running"]
    return found


def test_every_node_the_graph_binds_has_a_case_of_each_way():
    bound = tomllib.loads((layout.located(plugin_home.PLACE).adapter_contracts / "graph.toml").read_text())["nodes"]
    ways = {(p.values[0].node, p.values[0].how) for p in CASES} | {("reviews.review", "refused")}     # its own test's
    assert set(NODES.values()) == set(bound)
    assert {(n, how) for n in NODES.values() for how in COMMAND} <= ways


@pytest.mark.parametrize("stop, path, taken, returned", CASES)
def test_the_workflow_carries_on_a_batch_the_graph_left(source, tmp_path, monkeypatch, stop, path, taken, returned):
    world = World(tmp_path, stop=stop, **path)
    found = taken_over(source, world, monkeypatch)
    step = found.content
    assert (steps(step), step["instruction"]) == (taken, returned), step
    building = [t["task"] for t in step["tasks"]] if returned == "build task" else []
    assert building == ([] if returned != "build task" else [stop.task] if stop.task else ["t1", "t2"])
    # a finish returned: the graph's refusal of it and the advance's, in a row
    assert (step["refused"], step["refused finishes"]) == ((BREAKING, 2) if returned == "finish task" else (None, None))
    if returned == "fix task":
        assert step["task"]["task"] == "t2" and step["merge branch"] == "%s-i1" % BATCH
    if returned == "fix finding":
        assert [f["finding"] for f in step["findings to fix"]] == ["f1"]
    ends = "abandoned" if path.get("items") == ["i2"] else "awaiting-merge"
    if ends == "abandoned":
        assert found.outcome == "refused" and [e["reason"] for e in found.errors] == ["batch abandoned"]
    assert carried_on(world, step) == ends
    after = world.calls[world.calls.index(world.stopped) + 1:]
    assert len([c for c in after if "build task" in c]) == len([t for t in building if path.get("asks") is None])
    if stop.node == "reviews.conclude":      # the reply the reviewer had saved is the one concluded
        assert "by the workflow: review" not in after and world.reviews == 1
    parked = {i for i in path.get("items", ["i1", "i2"]) if find(world.root, i).status == "needs-input"}
    assert parked == set(path.get("asks", {}))


def test_a_reviewer_that_refused_is_asked_again(source, tmp_path, monkeypatch):
    """The graph keeps what a refused reviewer said at the findings file: the advance finds no finding in it, returns
    the review with the refusal, and concludes the next reply."""
    world = World(tmp_path, stop=Stop("reviews.review", "refused"))
    step = taken_over(source, world, monkeypatch).content
    assert (steps(step), step["instruction"], step["refused"]) == ([], "review change", OUTSIDE)
    assert carried_on(world, step) == "awaiting-merge" and world.reviews == 1


def test_a_second_reply_outside_the_findings_form_is_asked_again(source, tmp_path, monkeypatch):
    world = World(tmp_path)
    with monkeypatch.context() as unformed:
        agent = world.agent
        unformed.setattr(world, "agent", lambda name, prompt: agent(name, prompt) if name != "pr-reviewer" else
                         'It is fine.\n\n{"outcome": "done"}')
        step = taken_over(source, world, monkeypatch).content
    assert "replied reason:%s" % OUTSIDE in world.final["errors"][0]["names"]
    assert (steps(step), step["instruction"], step["refused"]) == ([], "review change", OUTSIDE)
    assert carried_on(world, step) == "awaiting-merge" and world.reviews == 1


def test_a_scenario_of_no_item_s_that_breaks_twice_is_looked_at_again(source, tmp_path, monkeypatch):
    world = World(tmp_path, breaks=2)
    step = taken_over(source, world, monkeypatch).content
    assert world.final["reason"] == "breaking scenario"
    assert (steps(step), step["instruction"]) == ([], "look at failure") and step["failed tests"] == [world.broken]
    assert carried_on(world, step) == "awaiting-merge"


@pytest.mark.parametrize("stop, refused", [
    (Stop("implementers.repair", how, after, "t2", 2), 3) for how in COMMAND for after in (False, True)] + [
    (Stop("batches.park", how, False, "t2"), 4) for how in COMMAND], ids=str)
def test_the_refused_finishes_the_graph_counted_go_on_being_counted(source, tmp_path, monkeypatch, stop, refused):
    """Two refused finishes of the graph's and one of the advance's park the item, as do three with the park the graph
    did not get to and the advance's."""
    world = World(tmp_path, stop=stop, refusals={"t2": [REFUSAL] * refused})
    step = taken_over(source, world, monkeypatch).content
    assert (steps(step), step["instruction"]) == (["park item", *TO_REVIEW], "review change")
    [parked] = [c for c in world.calls if c.startswith("batch park %s i2 --question" % BATCH)][-1:]
    assert "refused t2 %d times in a row" % refused in parked and BREAKING in parked
    assert world.calls.count("batch done %s t2" % BATCH) == refused
    assert carried_on(world, step) == "awaiting-merge" and find(world.root, "i2").status == "needs-input"


class Orphaned(AssertionError):
    """An agent of a killed run still runs once its batch is another run's."""


@pytest.mark.xfail(strict=True, raises=Orphaned, reason="i1513: a killed graph run leaves the agents it started running, "
                   "to write in a worktree another implementer is given")
def test_no_agent_of_a_killed_run_runs_once_its_batch_is_taken_over(source, tmp_path, monkeypatch):
    world = World(tmp_path, stop=Stop("implementers.build", "orphaned", task="t2"))
    step = taken_over(source, world, monkeypatch).content
    assert step["instruction"] == "build task" and [t["task"] for t in step["tasks"]] == ["t2"]
    if batch_driving.started(world.orphan) is not None:
        os.kill(world.orphan, signal.SIGKILL)
        raise Orphaned("the killed run's build of t2 still runs beside the one the workflow is asked for")


def advanced(repo, *words):
    """What the real advance, or the command `words`, returns of a batch really started."""
    done = work(repo, "batch", *(words or ("advance", "batch-1")), "--json")
    said = json.loads(done.stdout)
    assert said["outcome"] in ("returned", "done"), done.stdout + done.stderr
    return said["content"]


def killed_run(repo):
    """The batch held by the driving run of a graph whose process has ended, with no end asked; then the workflow's
    first run of it."""
    ended = subprocess.Popen([sys.executable, "-c", ""])
    held = batch_driving.take(repo, batch_plan.find(repo, "batch-1"), batch_driving.GRAPH_RUNNER)
    batch_driving.runs_in(repo, held, ended.pid)
    ended.wait()
    step = advanced(repo, "run", "batch-1")
    assert [r["status"] for r in batch_driving.kept(repo, "batch-1")] == ["ended", "running"]
    return step


def reviewed(repo, step):
    """The batch carried on from its review: a clean reply saved, it awaits its merge."""
    assert step["instruction"] == "review change" and step["refused"] is None, step
    with open(step["findings file"], "w", encoding="utf-8") as reply:
        reply.write("## Verdict\n\nReviewed.\n\n## Findings\n\nNone.\n")
    assert advanced(repo)["status"] == "awaiting-merge"


@pytest.fixture
def one_left(started):  # noqa: F811
    """The batch with t1 done and t2 running, its worktree made and nothing built in it."""
    resumed(started)
    build(started, "t1", "b1", ["r5"])
    assert work(started, "batch", "done", "batch-1", "t1").returncode == 0
    return started


def test_a_build_killed_before_its_commit_is_built_in_the_worktree_it_left(one_left):
    loose = tree(one_left, "t2") / "half.txt"
    loose.write_text("half\n")
    step = killed_run(one_left)
    assert step["instruction"] == "build task" and [t["task"] for t in step["tasks"]] == ["t2"] and loose.is_file()
    git(tree(one_left, "t2"), "add", "-A")
    build(one_left, "t2", "b2", ["r6"])
    reviewed(one_left, advanced(one_left))


def test_a_build_killed_after_its_commit_with_more_changes_is_refused_until_they_are_settled(one_left):
    build(one_left, "t2", "b2", ["r6"])
    (tree(one_left, "t2") / "half.txt").write_text("half\n")
    step = killed_run(one_left)
    assert step["instruction"] == "finish task" and step["task"]["task"] == "t2" and "half.txt" in step["refused"]
    git(tree(one_left, "t2"), "add", "-A")
    git(tree(one_left, "t2"), "commit", "-q", "-m", "the rest\n\nItem: b2")
    reviewed(one_left, advanced(one_left))


def merging(repo):
    """The worktree of t2 in the middle of a merge of t1's branch, the two in conflict."""
    for item in ("b1", "b2"):
        commit_on(repo, "batch-1-%s" % item, "src/shared.txt", "%s\n" % item, "shared\n\nItem: %s" % item)
    folder = tree(repo, "t2")
    merge = subprocess.run(["git", "merge", "-q", "--no-commit", "batch-1-b1"], cwd=folder, capture_output=True)
    assert merge.returncode and "src/shared.txt" in git(folder, "diff", "--name-only", "--diff-filter=U")
    return folder


@pytest.mark.parametrize("finished", [True, False])
def test_a_repair_killed_in_the_middle_of_a_merge_is_asked_again(one_left, finished):
    """The repair of a conflict, or of a finish refused: the merge it left is still there for the next one to end."""
    build(one_left, "t2", "b2", ["r6"])
    if finished:
        assert work(one_left, "batch", "done", "batch-1", "t2").returncode == 0
    folder = merging(one_left)
    step = killed_run(one_left)
    assert step["instruction"] == ("fix task" if finished else "finish task") and step["task"]["task"] == "t2"
    assert "src/shared.txt" in (step["files"] if finished else step["refused"])
    assert git(folder, "rev-parse", "MERGE_HEAD") == git(one_left, "rev-parse", "batch-1-b1")
    git(folder, "checkout", "--ours", "--", ".")
    git(folder, "add", "-A")
    git(folder, "commit", "-q", "-m", "merge batch-1-b1\n\nItem: b2")
    reviewed(one_left, advanced(one_left))
