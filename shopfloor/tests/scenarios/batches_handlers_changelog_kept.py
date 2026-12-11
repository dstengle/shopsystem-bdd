"""Handlers of batches' r385 (i1435), first in their keys' chains: a batch's workspace kept by a refused submit holds a
changelog its gather wrote, each task's changelog entry (batches_handlers_changelog's, committed on its branch) merged
there, written into the changelog and removed; a kept change of a task the workspace does not hold, a commit on the
task's branch made after, changes its entry's text. The When is `work batch review`; the Thens read `batch-1` as it was
pushed: the kept change an ancestor of its head, its changelog holding the entry's changed text under `## Unreleased`
and not the text the gather wrote, and its entries' folder holding none of the batch's (batches_handlers_changelog's)."""
import subprocess
import sys

import batch_changelog
import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
C = next(m for m in list(sys.modules.values())       # loaded before this module (vocab's sorted glob)
          if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_changelog.py"))
GROUPS = {"g385"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("changelog kept", {"changes": {}, "held": set()})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def changed_text(name):
    return "- **the change of the changelog entry %s, as its task changed it after the gather**\n" % name


@first("GivenK", "changelog")
def given_changelog(step):
    """`a changelog c1`: the changelog the workspace's gather writes."""
    if not mine(step):
        return False


@first("GivenK", "commit")
def given_change(step):
    """`a kept change k1`: a commit on its task's branch, as a later Given says."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
def given_holds(step):
    """`the changelog c1 holds the changelog entry c2`, `the workspace w1 holds the changelog c1`: the workspace's
    gather wrote the entry into the changelog (made once the batch is)."""
    if not mine(step):
        return False
    (k1, _), (k2, name) = F.parts(step)
    if (k1, k2) == ("changelog", "changelog entry"):
        world(step)["held"].add(name)
    elif (k1, k2) not in (("workspace", "changelog"), ("worktree", "changelog")):
        return False


@first("GivenDoes", "has")
def given_has(step):
    """`the task t1 has the kept change k1`: a commit on the task's branch, made once the batch is."""
    if not mine(step):
        return False
    (k1, task), (k2, change) = F.parts(step)
    if (k1, k2) not in (("task", "commit"), ("task", "kept change")):
        return False
    world(step)["changes"][change] = {"task": task}


@first("GivenDoesNot", "holds")
def given_not_held(step):
    """`the workspace w1 does not hold the kept change k1`: the commit is made after the workspace's gather."""
    if not mine(step):
        return False
    (k1, _), (_, change) = F.parts(step)
    if k1 not in ("workspace", "worktree") or change not in world(step)["changes"]:
        return False


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the changelog entry c2`: the commit changes the entry's text."""
    if not mine(step):
        return False
    (_, change), (k2, entry) = F.parts(step)
    if k2 != "changelog entry" or change not in world(step)["changes"]:
        return False
    world(step)["changes"][change]["entry"] = entry


def _workspace(step, name):
    """Once the batch is made: its workspace, as a refused submit keeps it, every task's branch merged and the entries
    gathered; then each kept change committed on its task's branch."""
    if not mine(step):
        return
    n = T.batch_name(step, name)
    tree = batch_git.tree_path(step.repo, n)
    batch_git.add_tree(step.repo, tree, n)
    tasks = step.context["given"]["task"]
    for task in tasks:
        T.git(step, "merge", "-q", "--no-ff", "-m", "merged\n\nItem: %s" % tasks[task]["item"],
              "%s-%s" % (n, B.ident(tasks[task]["item"])), cwd=tree)
    gathered = [type("Task", (), {"task": T.task_id(step, t)}) for t in tasks]
    assert batch_changelog.gather(tree, n, gathered, [tasks[t]["item"] for t in tasks]), (step.text, "no entry")
    held = T.git(step, "show", "HEAD:./%s" % C._rel(tree, plugin_home.CHANGELOG), cwd=tree)
    assert all(C.text_of(e).strip() in held for e in world(step)["held"]), held
    for change, it in world(step)["changes"].items():
        _commit(step, n, change, it["task"], it["entry"])


def _commit(step, n, change, task, entry):
    item = step.context["given"]["task"][task]["item"]
    top = T.outside(step) / ("kept-%s" % change)
    T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (n, B.ident(item)))
    tree = top / W.prefix(step.repo)
    rel = C.entry_rel(tree, n, T.task_id(step, task))
    (tree / rel).write_text(changed_text(entry))
    T.git(step, "commit", "-q", "-am", "the changelog entry changed\n\nItem: %s" % B.ident(item), cwd=tree)
    step.context.setdefault("commits", {})[change] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
    T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(_workspace)


def _keeps(step):
    """`the batches service keeps the kept change k1`: the submit succeeded and `batch-1` holds the commit."""
    if not mine(step) or "result" not in step.context:
        return False
    k, change = F.parts(step)[-1]
    if k not in ("commit", "kept change"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    held = subprocess.run(["git", "merge-base", "--is-ancestor", step.context["commits"][change],
                           T.batch_name(step, "b1")], cwd=step.repo).returncode == 0
    assert held, (step.text, "batch-1 does not hold the kept change")


@first("ThenDoes", "holds")
def then_holds(step):
    """`the changelog c3 holds the changelog entry c2`: the entry's changed text under `## Unreleased`, and not the
    text the workspace's gather wrote."""
    if not mine(step) or "result" not in step.context:
        return False
    (k1, _), (k2, entry) = F.parts(step)
    if (k1, k2) != ("changelog", "changelog entry"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    unreleased = C._show(step, plugin_home.CHANGELOG).split("## Unreleased", 1)[1].split("\n## ", 1)[0]
    lines = unreleased.splitlines()
    assert changed_text(entry).strip() in lines and C.text_of(entry).strip() not in lines, (step.text, unreleased)


def keeps(step):
    """A kept thing's Then (requested.py tries each kept-thing verb): the kept change's here, the changelog's
    batches_handlers_changelog's."""
    if not mine(step):
        return False
    found = _keeps(step)
    return C.then_keeps(step) if found is False else found


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    first("ThenDoes", _verb)(keeps)
