"""Handlers of batches' branches named by the context (r485-r488, b1027), each taking only a step of a scenario of its
groups (`mine`), first in its key's chain. The scenario's repository is the context folder that holds it (project_folder.py,
the `repo` fixture), below the top level of a git repository of its own, whose shop file, written there as the Givens
say, lists it by its context name and each other context folder it holds by that folder's name. `work batch start`
runs from it; the Thens read the batch's plan: its branch, `<context name>/batch-<n>`, and its task's,
`<context name>/batch-<n>-<item>`, each kept in git, the task's worktree on its branch. Of a shop of one context (r487)
no branch is named by a context. Of r488 this repository checks out a task's branch named by the context, the task's
plan committed on main, before `work idea` runs; backlog_handlers_upstream reads its refusal."""
import sys
from pathlib import Path

import batch_git
import batch_plan
from plumbing import layout, shop_layout

W, B, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g485", "g486", "g487", "g488"}
PLAN = ("---\nid: batch/ex.com/prod/ctx/batch-1\nkind: batch\nstatus: building\nbase: main\nforked_from: %s\n"
        "branch: %s\npull_request:\n---\n\n# batch-1\n\n## Tasks\n\n| task | item | status | branch |\n"
        "|---|---|---|---|\n| t1 | b1 | running | %s |\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def group(step):
    return next(iter(GROUPS & set(sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags)))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _shop(step):
    """{context folder: its context name} the Givens said the shop file holds, written as the top level's shop file."""
    held = step.context.setdefault("shop_holds", {})
    names = step.context.get("context_names", {})
    entries = {names.get(folder, folder): folder for folder in held}
    shop_layout.file(step.repo.parent).write_text(shop_layout.render(entries))
    return held


@first("GivenK", "context folder")
@first("GivenK", "shop file")
@first("GivenK", "context name")
@first("GivenK", "worktree")
@first("GivenK", "workspace name")
def given_thing(step):
    """`a context folder c3`, `a shop file s1`, `a context name c2`, `a workspace w1`, `a workspace name w2`: made by
    what the Givens say of them."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
@first("GivenDoes", "has")
def given_holds(step):
    """`the shop file s1 holds the context folder c3`, `the context folder c1 has the context name c2`; of r487 the
    workspace named by a context name the batch is not to keep (`the batch b1 has the workspace w1`, ...)."""
    if not mine(step):
        return False
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) == ("shop file", "context folder"):
        _shop(step)[n2] = True
    elif (k1, k2) == ("context folder", "context name"):
        assert step.repo.name == n1, (step.text, step.repo)
        step.context.setdefault("context_names", {})[n1] = n2
        _shop(step)
    elif (k1, k2) == ("task", "worktree"):
        step.context.setdefault("task_worktrees", {})[n2] = n1
    elif step.text.startswith("the shop file"):
        return False


@first("GivenDoes", "check out")
def given_checks_out(step):
    """`the context folder c1 holds this repository` (the `repo` fixture made it so), `no context folder holds this
    repository` (the scenario's repository is a folder of its own, no shop file above it), `the workspace w1 holds this
    repository` (a task's branch named by the context checked out once the repository is in git)."""
    if not mine(step):
        return False
    held = parts(step)[1] if len(parts(step)) > 1 else (None, None)
    if held[0] == "context folder":
        assert step.repo.name == held[1], (step.text, step.repo)
    elif held[0] == "worktree":
        step.context.setdefault("before_run", []).append(_tasked)
        task = step.context["task_worktrees"][held[1]]
        step.context.setdefault("task_branches", {})[task] = _named(step, "batch-1-b1")
    else:
        assert not shop_layout.file(step.repo).is_file() and not (step.repo.parent / ".git").exists(), step.text


def _named(step, branch):
    return "%s/%s" % (next(iter(step.context["context_names"].values())), branch)


def _tasked(step):
    """The task's plan committed on main, its branch named by the context, and that branch checked out."""
    plan = layout.located(step.repo).batches / "1" / "plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    branch = _named(step, "batch-1-b1")
    plan.write_text(PLAN % ("0" * 40, _named(step, "batch-1"), branch))
    W.init(step.repo)
    W.git(step.repo, "checkout", "-q", "-b", branch)


def _batch(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    found = batch_plan.batches(step.repo)
    assert [b.name for b in found] == ["batch-1"], (step.text, found)
    return found[0]


def _branch(step):
    """The branch the scenario's Thens are of: the batch's (r485), or the item i1's task's (r486)."""
    batch = _batch(step)
    if group(step) == "g486":
        return next(t.branch for t in batch.tasks if t.item == B.ident("i1"))
    return batch.branch


def _kept(step, branch):
    assert W.git(step.repo, "branch", "--list", branch).strip(), (step.text, branch, W.git(step.repo, "branch"))


@first("ThenDoes", "holds")
def then_holds(step):
    """`the workspace name w1 holds the context name c2`: the branch is `c2/batch-1`, or the task's `c2/batch-1-<item>`."""
    if not mine(step):
        return False
    branch, batch = _branch(step), _batch(step)
    want = _named(step, batch.name if group(step) == "g485" else "%s-%s" % (batch.name, B.ident("i1")))
    assert branch == want, (step.text, branch, want)


@first("ThenDoes", "has")
@first("ThenDoes", "keep")
def then_kept(step):
    """`the batches service keeps the workspace w2`, `the batch b1 has the workspace w2`, `the workspace w2 has the
    workspace name w1`: the branch kept in git; of r486 also `keeps the task t1`, `the item i1 has the task t1`, `the
    task t1 has the workspace w2`: the item's task's worktree on its branch."""
    if not mine(step):
        return False
    branch = _branch(step)
    _kept(step, branch)
    if group(step) == "g486":
        task = next(t for t in _batch(step).tasks if t.item == B.ident("i1"))
        assert batch_git.is_tree(batch_git.trees_dir(step.repo) / ("batch-1-%s" % task.task), branch), step.text


@first("ThenDoesNot", "keep")
def then_not_kept(step):
    """`the batches service does not keep the workspace w1`: of a shop of one context the batch's branch is `batch-1`,
    and no branch git keeps is named by a context."""
    if not mine(step):
        return False
    batch = _batch(step)
    assert batch.branch == batch.name and batch.tasks, (step.text, batch)
    branches = W.git(step.repo, "branch", "--format=%(refname:short)").split()
    assert not [b for b in branches if "/" in b], (step.text, branches)
