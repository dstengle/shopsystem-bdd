"""What test_batches_run_paths shares (i1385, decision 0193 design H): batches.run compiled by `spec compile --target
langgraph` over a copy of this context's spec (`compiled`), its program loaded as a module and run by its own main
(`run`), and a fixture batch (`World`) the run is routed over.

Only the program's process boundary is stood in for: its `subprocess`. A script command the program runs is the
fixture's stub of that command (`World.command`), which advances the fixture batch as the command would (a task
done, a refusal counted, an item parked, a review kept); `work batch route` alone runs for real, in the fixture's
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
import batch_queries
import batch_refusals
import langgraph_target
import shop_run
from backlog_testing import git, item_text
from batch_route_review import CONFLICTING, UNCITED
from batch_testing import commit_on
from plumbing import layout, plugin_home

OPERATION, BATCH = "batches.run", "batch-1"
URL = "https://github.com/ex/ctx/pull/1"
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


class World:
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

    def command(self, words):
        name, args = " ".join(words[:2]), words[2:]
        if words[0] == "directives":
            return {"outcome": "done", "content": "", "errors": []}
        stub = {"batch resume": self.resume, "batch done": self.finish, "batch review": self.submit,
                "batch brief": self.brief, "batch reviewed": self.conclude, "batch park": self.park,
                "batch abandon": self.abandon}[name]
        return stub(*args)

    def resume(self, batch):
        return done("%s: building" % batch)

    def finish(self, batch, tid):
        key = "%s-%s" % (batch, tid)
        queued = self.refusals.get(tid) or []
        if queued:
            reason, names = queued.pop(0)
            batch_refusals.count(self.root, key, reason)
            return refused(reason, names)
        batch_refusals.forget(self.root, key)
        held = self.batch()
        held.tasks = [batch_plan.Task(t.task, t.item, "done", t.branch) if t.task == tid else t for t in held.tasks]
        self.save(held)
        return done("%s done" % tid)

    def submit(self, batch):
        """`work batch review`'s checks as the queries read them: two conflicting tasks, else a kept change citing
        no item, refuse it, counted; else the batch is in review with its pull request."""
        held = self.batch()
        tasks = batch_queries.tasks(self.root, held)
        clash, bare = batch_queries.conflict(self.root, tasks), batch_queries.uncited(self.root, held, tasks)
        key = batch_refusals.submit_key(batch)
        if clash or bare:
            reason = CONFLICTING if clash else UNCITED
            batch_refusals.count(self.root, key, reason)
            return refused(reason, ["file:%s" % f for f in clash[2]] if clash else ["kept change:%s" % bare[0][1]])
        batch_refusals.forget(self.root, key)
        held.status, held.pull_request = "in-review", URL
        self.save(held)
        return done(URL)

    def brief(self, batch):
        scratch = batch_findings.scratch(self.root, batch, self.reviews + 1)
        scratch.mkdir(parents=True, exist_ok=True)
        findings = os.path.relpath(scratch / "findings.md", self.root)
        (scratch / "brief.md").write_text("Review the pull request %s.\n\nFindings file: %s\n" % (URL, findings))
        return done("brief written\n%s\n" % os.path.relpath(scratch / "brief.md", self.root))

    def round(self, k):
        """(the fix-now findings of review round k, numbered after the earlier rounds', the earlier ones)."""
        before = sum(len(r) for r in self.rounds[:k - 1])
        found = [batch_findings.Finding("f%d" % (before + j), "Important", "fix now", "fix %s" % item, item,
                                        "src/%s.txt:1" % item, "The line is not met.")
                 for j, item in enumerate(self.rounds[k - 1] if k <= len(self.rounds) else [], 1)]
        return found, ["f%d" % j for j in range(1, before + 1)]

    def conclude(self, batch):
        """`work batch reviewed`: the review round kept, the batch building while a fix-now finding is open, else
        awaiting merge."""
        self.reviews += 1
        held = self.batch()
        found, earlier = self.round(self.reviews)
        head = git(self.root, "rev-parse", held.tasks[0].branch).strip()
        ident = "review/ex.com/prod/ctx/%s/review-%d" % (batch, self.reviews)
        review = batch_findings.Review(self.reviews, batch, ident, URL, head, "%s..%s" % (held.forked_from, head),
                                       "fix-now" if found else "clean", "Reviewed.", found,
                                       {f: "fixed" for f in earlier})
        (self.root / batch_findings.rel_of(self.root, batch, self.reviews)).write_text(batch_findings.render(review))
        held.status = "building" if found else "awaiting-merge"
        self.save(held)
        return done("review %d: %s" % (self.reviews, review.result))

    def park(self, batch, item, *_question):
        self.set_item(item, "needs-input")
        return done("%s parked" % item)

    def abandon(self, batch):
        held = self.batch()
        held.status = "abandoned"
        self.save(held)
        return done("%s abandoned" % batch)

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
        elif "cites no item of the batch" in prompt:
            self.amend(branch, re.search(r"The commit (\S+) on", prompt).group(1), item)
        else:
            trailers = ["Item: %s" % item] + (["Finding: %s" % finding.group(1)] if finding else [])
            self.commit(branch, item, "%s %d\n" % (self.calls[-1], len(self.calls)), *trailers)
        return "Built and committed.\n\n%s" % json.dumps({"outcome": "done"})

    def amend(self, branch, kept, item):
        """The commit `kept` on `branch` amended to cite `item`, the commits after it picked again."""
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


def done(content):
    return {"outcome": "done", "content": content, "errors": []}


def refused(reason, names):
    return {"outcome": "refused", "content": None, "errors": [{"reason": reason, "names": names}]}
