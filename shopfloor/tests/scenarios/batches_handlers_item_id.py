"""batches' item of the item id form, `i<n>` (r244, r245, b1097), each handler taking only a step of a scenario of its
groups (`mine`), first in its key's chain. An item whose item id conforms to the item id form is written under
`i<n>` in place of backlog_world's `b<n>` (its `ident` patched for the scenario alone), so the whole batches world
(its file, its task's branch `batch-<n>-i<n>`, its commits' `Item: i<n>`, the plan's row) takes that id; an item
written before the Given that gives its form is written again under it. The Thens of r245 read the task `work batch
start` kept for the item: its worktree's folder and its branch, each holding the item's id."""
import re
import sys
from pathlib import Path

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g244", "g245"}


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


def _of(step):
    """{item id name: item name} of each `the item i1 has the item id i2`."""
    return step.context.setdefault("item_id_of", {})


@first("GivenK", "item id")
def given_id(step):
    """`an item id i2`: made by what the Givens say of it; the world's own item is given back at the opening, its line
    one that does not parse, so the plan has the scenario's one task."""
    if not mine(step):
        return False
    step.context["own_line"] = sys.modules["shop_readiness_world"].FAILING


@first("GivenDoes", "has")
def given_has(step):
    """`the item i1 has the item id i2`."""
    if not mine(step) or " has the item id " not in step.text:
        return False
    _of(step)[step.names[1]] = step.names[0]


@first("GivenDoes", "conform")
def given_conforms(step):
    """`the item id i2 conforms to the item id form`: the item it is of written under `i<n>` from now on."""
    if not mine(step) or step.nps[-1] != "the item id form":
        return False
    name = _of(step)[step.names[0]]
    forms = step.context.setdefault("item_id_form", set())
    if not forms:
        earlier = B.ident
        step.request.getfixturevalue("monkeypatch").setattr(
            B, "ident", lambda n: "i" + re.sub(r"^\D+", "", n) if n in forms else earlier(n))
    forms.add(name)
    rel = B.item_rel(step.context, name)
    if rel:     # written under b<n> by an earlier Given: written again under its id
        (step.repo / rel).unlink()
        B.write_item(step, name)


def _task(step):
    """(task id, item, branch) of the plan's task of the item, the one task `work batch start` kept."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    plans = layout.located(step.repo).batches.glob("*/plan.md")
    rows = [[c.strip() for c in line.strip("|").split("|")] for p in plans for line in p.read_text().splitlines()
            if re.match(r"\| t\d+ ", line)]
    assert [r[1] for r in rows] == [_ident(step)], (step.text, rows)
    return rows[0][0], rows[0][1], rows[0][3]


def _ident(step):
    return B.ident(next(iter(_of(step).values())))


@first("ThenDoes", "holds")
def name_holds(step):
    """`the workspace name w1 holds the item id i2`: the task's branch, its workspace's name, holds the item's id, of
    the item id form, as its last word (`batch-1-i1`)."""
    if not mine(step) or not re.match(r"the (workspace|worktree) name ", step.text):
        return False
    branch = _task(step)[2]
    assert _ident(step).startswith("i") and branch.endswith("-%s" % _ident(step)), (step.text, branch)


@first("ThenDoes", "has")
@first("ThenDoes", "keep")
def kept(step):
    """`the workspace w2 has the workspace name w1`, `the batches service keeps the task t1`, `the item i1 has the
    task t1`, `the task t1 has the workspace w2`: the plan's one task, of the item, its worktree on its branch."""
    if not mine(step):
        return False
    branch = _task(step)[2]
    trees = W.git(step.repo, "worktree", "list", "--porcelain")
    assert "branch refs/heads/%s\n" % branch in trees + "\n", (step.text, branch, trees)
