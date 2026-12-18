"""Handlers of batches' scenario of a batch opened with an item that holds a model line (r506, i1733), each taking only a
step of a scenario of its group (`mine`), first in its key's chain. Before `work batch start`'s world is prepared
(T.BEFORE_START), the domain-model fixture's specification is laid over the repository's, its module notes given the
work object item with the lifecycle of its status `open → closed`, and the context the work structure page as the
base's model gives it; the item i1 holds a line of notebook and the model line restating `object item` with the
transition `closed → open` too, so that its lay changes the work structure. The When is the world's `work batch
start`; the Thens read the item's task's worktree `batch-1-t<k>` off the batch's plan: its page is what `spec show
work` gives of it, and draws the item's transition."""
import re
import shutil
import sys
from pathlib import Path

import batch_git
import spec_modules
import spec_work_structure
from plumbing import layout, plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
GROUPS = {"g506"}
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
OBJECT = "object item\n  attributes: title (text)\n  lifecycle status: open → closed%s\n"
BLOCK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the person "
         "archives the note, the notes service shall keep the note.\n\n### notes model\n\n```model\n%s```"
         % (OBJECT % "; closed → open"))
DRAWN = ('  state "closed" as s1', "  s1 --> s0")      # the item's transition `closed → open`, drawn


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "model line")
@first("GivenK", "work structure page")
@first("GivenK", "worktree")
def given_instance(step):
    """`a model line m1`, `a work structure page w1`, `a workspace w2`: the world's (the module's doc)."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
def given_holds(step):
    """`the item i1 holds the model line m1`: written before the world is prepared (`modelled`)."""
    if not mine(step) or parts(step)[-1][0] != "model line":
        return False


def modelled(step):
    """T.BEFORE_START: the domain-model fixture's specification, its module notes given the work object item, and the
    base's page; the item i1 given its line of notebook and its model line."""
    if not mine(step):
        return
    shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
    module = spec_modules.path(step.repo, "notes")
    module.write_text(module.read_text().replace("\n```\n", "\n\n%s```\n" % (OBJECT % ""), 1))
    page = spec_work_structure.page(step.repo)
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(spec_work_structure.structure(step.repo)["text"], encoding="utf-8")
    B.write_item(step, "i1", sections={"Requirements": BLOCK})


T.BEFORE_START.append(modelled)


def _tree(step):
    """The context folder of the item i1's task's worktree, `batch-1-t<k>` on its branch, off the batch's plan."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    plan = layout.located(step.repo).batches / "1" / "plan.md"
    found = re.search(r"(?m)^\| (t\d+) \| %s \| \S+ \| (\S+) \|$" % B.ident("i1"),
                      plan.read_text() if plan.is_file() else "")
    assert found, (step.text, done.stdout, done.stderr)
    tree = batch_git.trees_dir(step.repo) / ("batch-1-%s" % found.group(1))
    assert batch_git.is_tree(tree, found.group(2)), (step.text, tree)
    return tree / W.prefix(step.repo)


@first("ThenDoesNot", "differ")
def page_current(step):
    """`the work structure page w1 does not differ from this work structure`: the task's worktree's page is what `spec
    show work` gives of the worktree, which draws the item's transition."""
    if not mine(step) or "result" not in step.context:
        return False
    tree = _tree(step)
    text = spec_work_structure.page(tree).read_text(encoding="utf-8")
    assert all(line in text.splitlines() for line in DRAWN), (step.text, text)
    assert text == spec_work_structure.structure(tree)["text"], (step.text, text)


@first("ThenDoes", "holds")
@first("ThenDoes", "keep")
@first("ThenDoes", "has")
def then_task(step):
    """`the workspace w2 holds the work structure page w1`: the worktree keeps the page; `the batches service keeps
    the task t1`, `the item i1 has the task t1`, `the task t1 has the workspace w2`: the plan's task of the item, its
    worktree on its branch."""
    if not mine(step) or "result" not in step.context:
        return False
    tree = _tree(step)
    if parts(step)[-1][0] == "work structure page":
        assert spec_work_structure.page(tree).is_file(), step.text
