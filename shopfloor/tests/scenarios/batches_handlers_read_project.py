"""Handlers of batches' scenarios of a batch monitored in the read object form by a session that works in a project
folder (r313, r314, i1376), each taking only a step of a scenario of its groups (`mine`), first in its key's chain;
batches_handlers_read_form makes the batch and runs `work batch status --json`.

The scenario's repository is the project folder below the top level of a git repository of its own (project_folder.py).
`a project folder p1` and `the session s1 works in the project folder p1` are batches_handlers_project's.
A file and the kept changes that touch it and conflict are the world's: a second task of an item of the batch's own,
and on each of the two tasks' branches a commit that writes `src/shared.txt` with a text of its own, so the kept change
of the first task's workspace conflicts with the second's on that file, named relative to the project folder. The Then
`the workspace w1 holds the project folder p1` reads the reply's workspace: its worktree the project folder in the
task's worktree, its index file there."""
import sys
from pathlib import Path

import batch_git
from plumbing import layout

T, F, B = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four", "shop_backlog_world"))
four, parts = F.four, F.parts
GROUPS = {"g313", "g314"}
SHARED = "src/shared.txt"
OTHER = "i94"       # the item of the second task, whose kept change the first's conflicts with


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _world(step):
    """batches_handlers_read_form's world: the things the Givens name and what relates them."""
    return step.context.setdefault("read form", {"things": {}, "rows": []})


@first("GivenK", "file")
def given_file(step):
    """A file: `src/shared.txt`, relative to the project folder."""
    if not mine(step):
        return False
    _world(step)["things"][step.names[0]] = "file"
    step.context.setdefault("read form files", {})[step.names[0]] = SHARED


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the file f1`: the kept change writes the file."""
    if not mine(step):
        return False
    (_, change), (_, file) = parts(step)
    _world(step)["rows"].append((change, "touches", file))


@first("GivenDoes", "conflict")
def given_conflicts(step):
    """`the kept change k1 conflicts with the kept change k2`: k1 the first task's, k2 the second task's."""
    if not mine(step):
        return False
    (_, one), (_, other) = parts(step)
    _world(step)["rows"].append((one, "conflicts with", other))
    step.context["read form conflict"] = (one, other)


def _second_task(step):
    """Before the batch is made: of a scenario with a conflict, an item of the batch's own with a task of its own."""
    if not mine(step) or "read form conflict" not in step.context:
        return
    B.write_item(step, OTHER, title="an item whose kept change conflicts", status="in-batch")
    first_batch = next(iter(step.context["given"]["batch"]))
    step.context["given"]["item"][OTHER] = {"batch": first_batch}
    step.context["given"]["task"]["_%s" % OTHER] = {"batch": first_batch, "item": OTHER, "status": "done"}


def _conflicting(step, name):
    """Once the batch is made: on each task's branch a commit that writes the shared file with a text of its own."""
    if not mine(step) or "read form conflict" not in step.context:
        return
    n = T.batch_name(step, name)
    kept = step.context.setdefault("read form kept", {})
    tasks = [f for f in step.context["given"]["task"].values() if f["batch"] == name]
    for change, task in zip(step.context["read form conflict"], tasks):
        b = B.ident(task["item"])
        top = T.outside(step) / ("tree-conflict-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (n, b))
        tree = top / T.W().prefix(step.repo)
        (tree / SHARED).parent.mkdir(exist_ok=True)
        (tree / SHARED).write_text("written by %s\n" % b)
        T.git(step, "add", "-A", cwd=tree)
        T.git(step, "commit", "-q", "-m", "share %s\n\nItem: %s" % (b, b), cwd=tree)
        kept[change] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
        T.git(step, "worktree", "remove", "--force", str(top))


T.BEFORE_BATCH.append(_second_task)
T.AFTER_BATCH.append(_conflicting)


@first("ThenDoes", "holds")
def then_holds(step):
    """`the workspace w1 holds the project folder p1`: the reply's workspace's worktree is the project folder in the
    task's worktree, at its place below the top level, its index file there."""
    if not mine(step):
        return False
    (k1, workspace), (k2, folder) = parts(step)
    if (k1, k2) != ("worktree", "project folder"):
        return False
    reply, ident = _world(step)["reply"], step.context["read form ids"][workspace]
    found = next((o for o in reply.get("workspaces") or [] if o.get("id") == ident), None)
    assert found is not None, (step.text, reply)
    want = batch_git.trees_dir(step.repo) / ident / folder
    assert found["worktree"] and Path(found["worktree"]).resolve() == want.resolve(), (step.text, found, want)
    assert layout.located(Path(found["worktree"])).index.is_file(), (step.text, found)
