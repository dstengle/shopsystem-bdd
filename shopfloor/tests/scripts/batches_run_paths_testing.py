"""What test_batches_run_paths shares (i1385, decision 0193 design H): batches.run compiled by `spec compile --target
langgraph` over a copy of this context's spec (`compiled`), its program loaded as a module and run by its own main
(`run`), and a fixture batch (`World`) the run is routed over.

Only the program's process boundary is stood in for: its `subprocess`. A script command the program runs is the
fixture's stub of that command (`World.command`), which advances the fixture batch as the command would (a task
done, a refusal counted, an item parked, a review kept: batches_run_paths_stubs); `work batch route` alone runs for real, in the fixture's
folder. A plugin agent's `claude -p` is a scripted agent (`World.agent`), which reads the task, the item and the
finding off the prompt the program wrote, commits on the task's branch as an implementer would and replies with the
JSON the prompt asks for; the reviewer's reply is the path's review round."""
import contextlib
import dataclasses
import importlib.util
import io
import json
import os
import re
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
from batch_testing import commit_on
from batches_run_paths_stubs import BATCH, Stubs
from plumbing import layout, plugin_home

OPERATION = "batches.run"
COMMANDS = {"batches.resume": "work batch resume", "batches.finish": "work batch done",
            "batches.submit": "work batch review", "batches.brief": "work batch brief",
            "reviews.conclude": "work batch reviewed", "batches.park": "work batch park",
            "batches.abandon": "work batch abandon"}
AGENTS = {"implementers.build": "batch-implementer", "implementers.repair": "batch-implementer",
          "implementers.correct": "batch-implementer", "reviews.review": "pr-reviewer"}


def context(folder):
    """A copy of this context's spec in `folder`, a git repository with an identity: its layout."""
    layout.located(plugin_home.PLACE).copy_spec(folder)
    git(folder, "init", "-q", "-b", "main")
    for key, value in (("user.name", "T"), ("user.email", "t@example.com"), ("commit.gpgsign", "false")):
        git(folder, "config", key, value)
    return layout.located(folder)


def compiled(folder):
    """The program `spec compile --target langgraph` writes for batches.run in a copy of this context, the plugin at
    its place there and a graph adapter contract binding each node to its command or agent: its source."""
    lay = context(folder)
    os.symlink(plugin_home.HOME, lay.folder / Path(plugin_home.HOME).relative_to(plugin_home.PLACE))
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        "".join('[nodes."%s"]\ncommand = "%s"\n' % b for b in COMMANDS.items())
        + "".join('[nodes."%s"]\nagent = "%s"\n' % b for b in AGENTS.items()))
    done = shop_run.run("shop", "spec", "compile", "--target", "langgraph", "--operation", OPERATION, "--json",
                        cwd=lay.folder)
    said = json.loads(done.stdout)
    assert said["outcome"] == "returned", done.stdout + done.stderr
    return said["content"]["source"]


def run(source, world):
    """The program run over the world's batch by its own main: its final state, or its refusal, as it prints it."""
    path = world.root / "run" / "program.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source)
    spec = importlib.util.spec_from_file_location("batches_run_%s" % id(world), path)
    program = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(program)
    program.CONTEXT = str(world.root)
    program.subprocess = types.SimpleNamespace(run=world.process, Popen=world.claude, PIPE=subprocess.PIPE,
                                               TimeoutExpired=subprocess.TimeoutExpired)
    argv, out = sys.argv, io.StringIO()
    sys.argv = ["program", "--inputs", json.dumps({"batch": BATCH}), "--run-folder", str(path.parent)]
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            program.main()
    finally:
        sys.argv = argv
    return json.loads(out.getvalue())


class World(Stubs):
    """A building fixture batch of one running task an item (`items`), each on its branch `batch-1-<item>` after its
    lines commit, and the path's script: the refusals each task's finish gives first (`refusals`, {task: [(reason,
    names)]}), the question each item's build asks (`asks`, {item: question}) and the fix-now findings each review
    round leaves ([[item]]); a review round past the last is clean."""

    def __init__(self, folder, items, refusals=None, asks=None, rounds=()):
        self.lay = context(folder)
        self.root = self.lay.folder
        self.refusals, self.asks, self.rounds = refusals or {}, asks or {}, list(rounds)
        self.lock, self.calls, self.reviews = threading.RLock(), [], 0
        self.lay.backlog.mkdir(parents=True, exist_ok=True)
        for item in items:
            self.lay.backlog.joinpath("%s.md" % item).write_text(item_text(item, title="Item %s" % item,
                                                                           status="in-batch"))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "the backlog")
        forked = git(self.root, "rev-parse", "HEAD").strip()
        tasks = [batch_plan.Task("t%d" % k, item, "running", "%s-%s" % (BATCH, item)) for k, item in enumerate(items, 1)]
        for task in tasks:
            git(self.root, "branch", task.branch, forked)
            commit_on(self.root, task.branch, "lines/%s.txt" % task.item, "lines\n",
                      "%s: the requirement lines of %s\n\nItem: %s" % (BATCH, task.item, task.item))
        git(self.root, "branch", BATCH, forked)
        self.save(batch_plan.Batch(BATCH, "batch/ex.com/prod/ctx/%s" % BATCH, "building", "main", forked, BATCH,
                                   None, tasks))

    # the fixture batch, read and written as the commands keep it
    def batch(self):
        return batch_plan.find(self.root, BATCH)

    def save(self, batch):
        path = self.root / batch_plan.rel_of(self.root, BATCH)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(batch_plan.render(batch))

    def task(self, tid):
        return batch_plan.task(self.batch(), tid)

    def set_item(self, item, status):
        path = self.lay.backlog / ("%s.md" % item)
        path.write_text(re.sub(r"(?m)^status: .*$", "status: %s" % status, path.read_text(), count=1))

    def commit(self, branch, item, text, *trailers):
        """A commit on `branch` of `src/<item>.txt` holding `text`, ending with `trailers`: its sha."""
        message = "%s's code\n\n%s" % (item, "\n".join(trailers)) if trailers else "%s's code" % item
        return commit_on(self.root, branch, "src/%s.txt" % item, text, message)

    # the process boundary of the program: the route real, every other command the stub of its command
    def process(self, argv, **kwargs):
        words = [w for w in argv[2:] if w != "--json"]
        if words[:2] == ["batch", "route"]:
            python, program, *args = argv
            passed = {k: v for k, v in kwargs.items() if k not in ("text", "capture_output")}
            return shop_run.run(program, *args, python=python, **passed)
        with self.lock:
            self.calls.append(" ".join(words))
            said = self.command(words)
        return subprocess.CompletedProcess(argv, 0, json.dumps(said), "")

    def claude(self, args, **_kwargs):
        """A scripted agent's `claude -p`: its reply as claude's final result, with no cost."""
        prompt, agent = args[args.index("-p") + 1], args[args.index("--agent") + 1]
        with self.lock:
            self.calls.append(agent)
            text = self.agent(agent, prompt)
        out = json.dumps({"result": text, "total_cost_usd": 0.0, "is_error": False})
        return types.SimpleNamespace(communicate=lambda **_wait: (out, ""), terminate=lambda: None)

    def agent(self, agent, prompt):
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
        self.calls[-1] = "%s %s" % ("correct" if finding else "build" if prompt.startswith("You build") else "repair",
                                    finding.group(1) if finding else tid.group(1))
        if item in self.asks and not finding:
            return "I cannot tell which reading is meant.\n\n%s" % json.dumps(
                {"outcome": "refused", "reason": "open question", "question": self.asks[item]})
        if "merge %s-" % BATCH in prompt:
            self.merge(branch, re.search(r"conflicts with (\S+) in", prompt).group(1), item)
        elif "cites no item of the batch" in prompt or "- kept change citing no item: kept change:" in prompt:
            self.amend(branch, re.search(r"The commit (\S+) on|kept change citing no item: kept change:(\S+)",
                                         prompt).group(1, 2), item)
        else:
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

