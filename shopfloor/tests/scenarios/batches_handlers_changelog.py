"""Handlers of batches' scenarios of a task's changelog entry (r295, r296, b1185), each taking only a step of a scenario
of one of their groups (`mine`), first in its key's chain. A task that has a changelog entry is given an item of its
own (the world's `i93` the first's, `i94` and on the others'), and once the batch is made its branch holds a commit
citing that item that adds its entry, `batch-1-t<k>.md` in the changelog entries' folder (plugin_home's, in the
scenario's repository), its text naming the entry. Under `work batch review` (g295) the Thens read `batch-1` as it
was pushed: its changelog holds each entry's text under `## Unreleased`, and the entries' folder holds none of the
batch's. Under `work batch done` (g296) the kept change that touches the entry is that commit, beside the chore's own
file."""
import sys

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g295", "g296", "g385"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("changelog", {"entries": {}, "of": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _rel(tree, path):
    """The path `path` of the plugin as the scenario's repository `tree` keeps it, as text from there."""
    return plugin_home.in_tree(tree, path).relative_to(tree).as_posix()


def entry_rel(tree, batch, task):
    """The changelog entry of the plan's task `task` of the batch `batch`, as text from the repository `tree`."""
    return "%s/%s-%s.md" % (_rel(tree, plugin_home.CHANGELOG_ENTRIES), batch, task)


def text_of(name):
    return "- **the change of the changelog entry %s**\n" % name


@first("GivenK", "changelog entry")
def given_entry(step):
    """A changelog entry: its text names it; the Given that a task has it places it."""
    if not mine(step):
        return False
    world(step)["entries"][step.names[0]] = None


@first("GivenDoes", "has")
def given_has(step):
    """`the task t1 has the changelog entry c1`: the entry is the task's, committed on its branch once it is made."""
    if not mine(step):
        return False
    (k1, task), (k2, entry) = parts(step)
    if (k1, k2) != ("task", "changelog entry"):
        return False
    world(step)["entries"][entry] = task
    world(step)["of"][task] = entry


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the changelog entry c2`: the commit that adds the entry on the task's branch."""
    if not mine(step):
        return False
    (k1, _), (k2, entry) = parts(step)
    if (k1, k2) != ("commit", "changelog entry"):
        return False
    assert world(step)["entries"].get(entry), (step.text, "no task has the changelog entry")


@first("GivenDoesNot", "fail")
def given_chore_passes(step):
    """`the chore c1 does not break in the workspace w1`: its check, batches_handlers_chore's, one that passes."""
    if not mine(step):
        return False
    (k1, chore), _ = parts(step)
    if k1 != "chore":
        return False
    assert step.context["chores"][chore]["check"] == "true", (step.text, step.context["chores"][chore])


def _own_items(step):
    """Before the batch is made: each task that has a changelog entry, past the first, given an item of its own."""
    if not mine(step) or "g295" not in _tags(step):
        return
    tasks = step.context["given"]["task"]
    batch = next(iter(step.context["given"]["batch"]))
    for k, task in enumerate(list(world(step)["of"])[1:], 94):
        item = "i%d" % k
        B.write_item(step, item, title="an item whose task has a changelog entry", status="in-batch")
        step.context["given"]["item"][item] = {"batch": batch}
        tasks[task] = dict(tasks[task], item=item)


T.BEFORE_BATCH.append(_own_items)


def _tags(step):
    return set(sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags)


def _entries(step, name):
    """Once the batch is made: each task's changelog entry committed on its branch, citing its item."""
    if not mine(step):
        return
    n = T.batch_name(step, name)
    for task, entry in world(step)["of"].items():
        b = B.ident(step.context["given"]["task"][task]["item"])
        top = T.outside(step) / ("entry-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (n, b))
        tree = top / W.prefix(step.repo)
        rel = entry_rel(tree, n, T.task_id(step, task))
        (tree / rel).parent.mkdir(parents=True, exist_ok=True)
        (tree / rel).write_text(text_of(entry))
        T.git(step, "add", "--", rel, cwd=tree)
        T.git(step, "commit", "-q", "-m", "the changelog entry of %s\n\nItem: %s" % (b, b), cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(_entries)


def then_keeps(step):
    """`the batches service keeps the changelog c2`: the submit succeeded, and `batch-1` holds the changelog."""
    if not mine(step) or "result" not in step.context:
        return False
    k, _ = parts(step)[-1]
    if k != "changelog":
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    text = _show(step, plugin_home.CHANGELOG)
    assert "## Unreleased" in text, (step.text, text)


def _show(step, path):
    """The file `path` of the plugin on `batch-1`, as the repository keeps it."""
    return T.git(step, "show", "%s:./%s" % (T.batch_name(step, "b1"), _rel(step.repo, path)))


@first("ThenDoes", "holds")
def then_holds(step):
    """`the changelog c2 holds the changelog entry c1`: the entry's text under the changelog's `## Unreleased`."""
    if not mine(step) or "result" not in step.context:
        return False
    (k1, _), (k2, entry) = parts(step)
    if (k1, k2) != ("changelog", "changelog entry"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    unreleased = _show(step, plugin_home.CHANGELOG).split("## Unreleased", 1)[1].split("\n## ", 1)[0]
    assert text_of(entry).strip() in unreleased, (step.text, unreleased)


def then_keeps_not(step):
    """`the batches service does not keep the changelog entry c3`: no entry of the batch's tasks on `batch-1`."""
    if not mine(step) or "result" not in step.context:
        return False
    k, entry = parts(step)[-1]
    if k != "changelog entry":
        return False
    n = T.batch_name(step, "b1")
    task = world(step)["entries"][entry]
    rel = entry_rel(step.repo, n, T.task_id(step, task))
    listed = T.git(step, "ls-tree", "-r", "--name-only", n, "--", "./" + _rel(step.repo,
                                                                            plugin_home.CHANGELOG_ENTRIES))
    assert rel.rsplit("/", 1)[1] not in listed and n + "-" not in listed, (step.text, listed)


# requested.py tries a kept thing's Then with each of its verbs in turn until one passes: each takes this module's first
for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    first("ThenDoes", _verb)(then_keeps)
    first("ThenDoesNot", _verb)(then_keeps_not)
