"""What test_batches_run_paths shares (i1385, decision 0193 design H): batches.run compiled by `spec compile --target
langgraph` over a copy of this context's spec (`compiled`), its graph loaded as a module and run by its own main
(`run`), and a fixture batch (`World`) the run is routed over.

Only the graph's process boundary is stood in for: its `subprocess`. A script command the graph runs is the
fixture's stub of that command (`World.command`), which advances the fixture batch as the command would (a task
done, a refusal counted, an item parked, a review kept: batches_run_paths_stubs); `work batch route` alone runs for real, in the fixture's
folder. A plugin agent's `claude -p` is a scripted agent (`World.agent`), which reads the task, the item and the
finding off the prompt the graph wrote, commits on the task's branch as an implementer would and replies with the
outcome the prompt asks for; the reviewer's reply is the path's review round.

A run can be stopped at one node run (`World`'s `stop`, batches_run_paths_stubs' `Stop`, i1476): what runs the node is
refused, broken or killed there. A run to be killed is run in a child process of its own (`run_killed`), so that the
process its driving run names is a killed one."""
import contextlib
import dataclasses
import importlib.util
import io
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import types
from pathlib import Path

import batch_findings
import batch_plan
import langgraph_target
import shop_run
from backlog_testing import git, item_text
from batch_testing import block, commit_on
from batches_run_paths_stubs import BATCH, STOPPED, Stops, Stubs, refused
from plumbing import layout, plugin_home

OPERATION = "batches.run"


def context(folder):
    """A copy of this context's spec in `folder`, a git repository with an identity: its layout."""
    layout.located(plugin_home.PLACE).copy_spec(folder)
    git(folder, "init", "-q", "-b", "main")
    for key, value in (("user.name", "T"), ("user.email", "t@example.com"), ("commit.gpgsign", "false")):
        git(folder, "config", key, value)
    return layout.located(folder)


def compiled(folder):
    """The graph `spec compile --target langgraph` writes for batches.run in a copy of this context, the plugin at
    its place there and its graph adapter contract as the repository holds it (spec/adapters/graph.toml, i1413):
    its source."""
    lay = context(folder)
    os.symlink(plugin_home.HOME, lay.folder / Path(plugin_home.HOME).relative_to(plugin_home.PLACE))
    assert (lay.adapter_contracts / langgraph_target.CONTRACT).is_file(), lay.adapter_contracts
    done = shop_run.run("shop", "spec", "compile", "--target", "langgraph", "--operation", OPERATION, "--json",
                        cwd=lay.folder)
    said = json.loads(done.stdout)
    assert said["outcome"] == "returned", done.stdout + done.stderr
    return said["content"]["source"]


def run(source, world):
    """The graph run over the world's batch by its own main: its final state, or its refusal, as it prints it."""
    path = world.root / "run" / "graph.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source)
    spec = importlib.util.spec_from_file_location("batches_run_%s" % id(world), path)
    graph = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(graph)
    graph.CONTEXT = str(world.root)
    graph.subprocess = types.SimpleNamespace(run=world.process, Popen=world.claude, PIPE=subprocess.PIPE,
                                               TimeoutExpired=subprocess.TimeoutExpired)
    argv, out = sys.argv, io.StringIO()
    sys.argv = ["graph", "--inputs", json.dumps({"batch": BATCH}), "--run-folder", str(path.parent)]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            graph.main()
    finally:
        sys.argv = argv
    return json.loads(out.getvalue())


def run_killed(source, world):
    """The graph run over the world's batch in a child process, which the world's stop kills: what it knew as it was
    killed is the world's again. A child that is not killed in two minutes, or ends by itself, fails the test."""
    child = os.fork()
    if not child:
        try:
            signal.alarm(120)
            run(source, world)
        finally:
            os._exit(1)
    ended = os.waitpid(child, 0)[1]
    assert os.WIFSIGNALED(ended) and os.WTERMSIG(ended) == signal.SIGKILL, "the graph was not killed: %s" % ended
    world.outlived()


def left_at(world, source):
    """The graph run until it stops, at the world's stop where it has one and with nothing run after it, its final state
    the world's `final`: whether it was killed."""
    stop = world.stop
    killed = stop is not None and stop.how in ("killed", "orphaned")
    if killed:
        run_killed(source, world)
    else:
        world.final = run(source, world)
        assert world.final["outcome"] == ("broken" if stop and stop.how == "bad usage" else "refused"), world.final
    if stop:
        assert world.stopped and world.calls[-1] == world.stopped, world.calls
        assert killed or world.final["runs"][-1]["node"] == stop.node, world.final
    return killed


class World(Stops, Stubs):
    """A building fixture batch of one running task an item (`items`), each on its branch `batch-1-<item>` after its
    lines commit, and the path's script: the refusals each task's finish gives first (`refusals`, {task: [(reason,
    names)]}), the question each item's build asks (`asks`, {item: question}), or, `on` "correct", its finding's
    correction, the answer a settler gives it
    (`answers`, {item: answer}; it fails to settle any other), amending the items of `amends`, the correction of those of
    `settled` then making no commit, asked again by the items of `again`, and the
    fix-now findings each review round leaves ([[item]]); a review round past the last is clean. Each item holds one
    requirement line, so its task is built (batches r398), never finished with nothing to build (r370). `breaks`
    submits are refused for a scenario of no item's that breaks (`broken`), the run stops at `stop`, the tasks start
    in `status`, with `shared` their branches conflict, and the first `unformed` replies of the reviewer are
    outside the findings form."""

    def __init__(self, folder, items=("i1", "i2"), refusals=None, asks=None, rounds=(), breaks=0, stop=None,
                 status="running", shared=False, unformed=0, answers=None, again=(), on="build", amends=(), settled=()):
        self.lay = context(folder)
        self.root = self.lay.folder
        # its own lists, which its finishes empty: the cases of one node share the path they are given
        self.refusals = {task: list(queued) for task, queued in (refusals or {}).items()}
        self.asks, self.rounds = asks or {}, list(rounds)
        self.answers, self.again, self.on, self.amends = answers or {}, again, on, amends
        self.lock, self.calls, self.reviews, self.settled = threading.RLock(), [], 0, settled
        self.breaks, self.unformed = breaks, unformed
        self.stop = stop and dataclasses.replace(stop)      # its count its own
        test = self.lay.scenario_test("batches")       # of a capability no item holds a line of
        test.parent.mkdir(parents=True, exist_ok=True)
        test.write_text("def test_of_no_item():\n    assert False\n")
        self.broken = "%s::test_of_no_item" % self.lay.relative(test)
        self.lay.backlog.mkdir(parents=True, exist_ok=True)
        for item in items:
            self.lay.backlog.joinpath("%s.md" % item).write_text(item_text(
                item, title="Item %s" % item, status="in-batch",
                body="\n## Requirements\n\n%s\n" % block("Item %s" % item, "A line of %s." % item)))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "the backlog")
        forked = git(self.root, "rev-parse", "HEAD").strip()
        tasks = [batch_plan.Task("t%d" % k, item, status, "%s-%s" % (BATCH, item)) for k, item in enumerate(items, 1)]
        for task in tasks:
            git(self.root, "branch", task.branch, forked)
            commit_on(self.root, task.branch, "lines/%s.txt" % task.item, "lines\n",
                      "%s: the requirement lines of %s\n\nItem: %s" % (BATCH, task.item, task.item))
            if shared:
                commit_on(self.root, task.branch, "src/shared.txt", "%s\n" % task.item, "shared\n\nItem: %s" % task.item)
        git(self.root, "branch", BATCH, forked)
        self.save(batch_plan.Batch(BATCH, "batch/ex.com/prod/ctx/%s" % BATCH, "building", "main", forked, BATCH,
                                   None, tasks))

    # the fixture batch, read and written as the commands keep it
    def batch(self):
        return batch_plan.find(self.root, BATCH)

    def save(self, batch):
        path = self.root / batch_plan.rel_of(self.root, BATCH)
        path.parent.mkdir(parents=True, exist_ok=True)
        whole = path.with_suffix(".whole")      # put in place at once: the route reads the plan outside the lock
        whole.write_text(batch_plan.render(batch))
        whole.replace(path)

    def task(self, tid):
        return batch_plan.task(self.batch(), tid)

    def set_item(self, item, status):
        path = self.lay.backlog / ("%s.md" % item)
        path.write_text(re.sub(r"(?m)^status: .*$", "status: %s" % status, path.read_text(), count=1))

    def commit(self, branch, item, text, *trailers):
        """A commit on `branch` of `src/<item>.txt` holding `text`, ending with `trailers`: its sha."""
        message = "%s's code\n\n%s" % (item, "\n".join(trailers)) if trailers else "%s's code" % item
        return commit_on(self.root, branch, "src/%s.txt" % item, text, message)

    # the process boundary of the graph: the route real, every other command the stub of its command
    def process(self, argv, **kwargs):
        words = [w for w in argv[2:] if w != "--json"]
        if words[:2] == ["batch", "route"]:
            python, graph, *args = argv
            passed = {k: v for k, v in kwargs.items() if k not in ("text", "capture_output")}
            return shop_run.run(graph, *args, python=python, **passed)
        stops = self.meets(" ".join(words[:2]), next((t.task for t in self.held() if {t.task, t.item} & set(words)), None))
        with self.lock:
            self.calls.append(" ".join(words))
            said = self.command(words) if not stops or self.stop.after else None
            how = self.halted() if stops else None
            if how == "broken":
                return subprocess.CompletedProcess(argv, 1, "", "Traceback: %s" % STOPPED)
            if how:
                said = refused("bad usage", []) if how == "bad usage" else self.refuse(words)
        return subprocess.CompletedProcess(argv, 0, json.dumps(said), "")

    def held(self):
        with self.lock:
            return self.batch().tasks

    def claude(self, args, **_kwargs):
        """A scripted agent's `claude -p`: its prose as an event, then claude's final result, with no cost: its
        `result` the reply, or, for an agent held to a reply schema, its `structured_output` the JSON the reply ends
        with; stopped, the reply of an agent that
        cannot go on, or an error."""
        prompt, agent = args[args.index("-p") + 1], args[args.index("--agent") + 1]
        about = re.search(r"\b[Tt]ask (t\d+) of ", prompt)
        kind = "mend" if "--resume" in args else self.kind(agent, prompt)
        stops = self.meets(kind, about and about.group(1))
        with self.lock:
            self.calls.append(kind)
            text = self.agent(agent, prompt) if not stops or self.stop.after else None
            how = self.halted() if stops else None
            if how:
                text = "I cannot go on.\n\n%s" % json.dumps({"outcome": how, "reason": STOPPED})
        final = {"type": "result", "result": text, "total_cost_usd": 0.0, "is_error": how == "broken"}
        if "--json-schema" in args:
            text, _, final["result"] = text.rpartition("\n\n")
            final["structured_output"] = json.loads(final["result"])
        out = "\n".join(json.dumps(e) for e in (
            {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}, final))
        return types.SimpleNamespace(communicate=lambda **_wait: (out, ""), terminate=lambda: None)

    def kind(self, agent, prompt):
        return ("review" if agent == "pr-reviewer" else "settle" if agent == "question-settler"
                else "correct" if re.search(r"\bfinding f\d+ open\b", prompt)
                else "build" if prompt.startswith("You build") else "repair")

    def agent(self, agent, prompt):
        if agent == "pr-reviewer" and self.unformed:
            self.unformed -= 1
            return 'It is fine.\n\n{"outcome": "done"}'
        if agent == "pr-reviewer":
            found, earlier = self.round(self.reviews + 1)
            return "## Verdict\n\nReviewed.\n\n## Findings\n\n%s\n%s\n%s" % (
                "\n\n".join(batch_findings._finding_text(dataclasses.replace(f, fid=None)) for f in found) or "None.",
                "\n## Earlier findings\n%s" % "".join("- %s: fixed\n" % f for f in earlier) if earlier else "",
                json.dumps({"outcome": "done"}))
        tid = re.search(r"\b[Tt]ask (t\d+) of ", prompt)
        item = re.search(r"\bitem (i\d+)\b", prompt).group(1)
        finding = re.search(r"\bfinding (f\d+) open\b", prompt)
        branch = "%s-%s" % (BATCH, item)
        self.calls[-1] = "%s %s" % (self.kind(agent, prompt), finding.group(1) if finding else tid.group(1))
        if agent == "question-settler":
            assert self.asks[item] in prompt, prompt
            if item in self.amends:
                about = re.search(r"\breview finding (f\d+)\b", prompt)
                self.amended(item, about and about.group(1))
            return "I read the item.\n\n%s" % json.dumps({"outcome": "done", "answer": self.answers[item]}
                                                          if item in self.answers else {"outcome": "failed"})
        told = item in self.answers and "Answer: %s" % self.answers[item] in prompt
        if item in self.asks and bool(finding) == (self.on == "correct") and (not told or item in self.again):
            return "I cannot tell which reading is meant.\n\n%s" % json.dumps(
                {"outcome": "refused", "reason": "open question", "question": self.asks[item]})
        if "merge %s-" % BATCH in prompt:
            self.merge(branch, re.search(r"conflicts with (\S+) in", prompt).group(1), item)
        elif "cites no item of the batch" in prompt or "- kept change citing no item: kept change:" in prompt:
            self.amend(branch, re.search(r"The commit (\S+) on|kept change citing no item: kept change:(\S+)",
                                         prompt).group(1, 2), item)
        elif not (finding and item in self.settled):
            trailers = ["Item: %s" % item] + (["Finding: %s" % finding.group(1)] if finding else [])
            self.commit(branch, item, "%s %d\n" % (self.calls[-1], len(self.calls)), *trailers)
        return "Built and committed.\n\n%s" % json.dumps({"outcome": "done"})

    def amend(self, branch, kept, item):
        """The commit `kept` on `branch` (or the first of `kept` named) amended to cite `item`, the commits after it
        picked again."""
        kept = next(k for k in kept if k) if isinstance(kept, tuple) else kept
        tree = Path(tempfile.mkdtemp(prefix="amend-")) / "tree"
        git(self.root, "worktree", "add", "-q", str(tree), branch)
        after = git(tree, "rev-list", "--reverse", "%s..HEAD" % kept).split()
        git(tree, "reset", "-q", "--hard", "%s~1" % kept)
        git(tree, "cherry-pick", kept)
        git(tree, "commit", "-q", "--amend", "-m", "%s's code\n\nItem: %s" % (item, item))
        for sha in after:
            git(tree, "cherry-pick", sha)
        git(self.root, "worktree", "remove", "--force", str(tree))

    def merge(self, branch, other, item):
        """`other` merged into `branch`, each file they conflict in settled with both sides' text."""
        tree = Path(tempfile.mkdtemp(prefix="merge-")) / "tree"
        git(self.root, "worktree", "add", "-q", str(tree), branch)
        subprocess.run(["git", "merge", "-q", "--no-ff", "--no-commit", other], cwd=tree, capture_output=True)
        for name in git(tree, "diff", "--name-only", "--diff-filter=U").split():
            (tree / name).write_text("both\n")
            git(tree, "add", name)
        git(tree, "commit", "-q", "--no-edit", "-m", "merge %s\n\nItem: %s" % (other, item))
        git(self.root, "worktree", "remove", "--force", str(tree))

