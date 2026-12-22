"""reviews' batch submitted again after an item an earlier submit merged was parked (r44-r47, i1838), each handler taking
only a step of these scenarios (`mine`), first in its key's chain. Over batches_world's batch, every item of it first
`in-batch`: a kept change is a commit on the branch of the item it cites, changing a line of its own of
`src/beside.txt`, nine lines on main before the batch forks; a task's changelog entry is committed on its branch, and the
in-batch item beside it has one too. `work batch review` is run and asserted to hold each, the plan put back to
`building`, and the item the scenario says is `needs-input` parked by `work batch park`; the When
(batches_handlers_more's) then submits again.

Of r47 a kept change that conflicts with the parked item's is made in two steps, as a fix is: each branch adds the same
file, a first submit merges both, and the in-batch item's branch then changes that file and is submitted a second time,
so the parked one's merge does not come off. The kept change that does not cite the item i5 is one of the item i1's.

The Thens read the batch's branch as it was pushed, and the refusal."""
import sys
from pathlib import Path

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
C = next(m for m in list(sys.modules.values())       # loaded before this module (vocab's sorted glob)
          if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_changelog.py"))
parts = F.parts
GROUPS = {"r44", "r45", "r46", "r47"}
BESIDE = "src/beside.txt"
LINES = 9


def _tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return set(found.tags) if found is not None and Path(found.feature.filename).stem == "reviews" else set()


def mine(step):
    return bool(GROUPS & _tags(step))


def first(template, term):
    """`four`, the handler put first in its key's chain, asked only of these scenarios' steps."""
    def mark(fn):
        F.four(template, term, "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("parked merge", {"cites": {}, "conflicts": {}, "entries": {}})


def _kinds(step):
    return [k for k, _ in parts(step)]


@first("GivenK", "changelog entry")
@first("GivenK", "changelog")
def given_changelog(step):
    """`a changelog entry c1`, `a changelog c2`: made by the entry's task and by the first submit."""


@first("GivenDoes", "cite")
def cites(step):
    """`the kept change k1 cites the item i1`: a commit on that item's branch (batches_handlers4 records it too)."""
    (_, change), (_, item) = parts(step)
    world(step)["cites"][change] = item
    path = step.repo / BESIDE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join("line %d\n" % n for n in range(1, LINES + 1)))
    return False


@first("GivenDoesNot", "cite")
def cites_not(step):
    """`the kept change k5 does not cite the item i5`: it is one of the first item's."""
    world(step)["cites"][parts(step)[0][1]] = next(iter(step.context["given"]["item"]))


@first("GivenDoes", "conflict")
def conflicts(step):
    (_, one), (_, other) = parts(step)
    world(step)["conflicts"][one] = other


@first("GivenDoesNot", "conflict")
def conflicts_none(step):
    """`no kept change conflicts with a kept change`: each changes a line of its own."""


@first("GivenDoes", "holds")
def holds_given(step):
    """A workspace holds a kept change, or a changelog, and a changelog the entry: asserted of the first submit."""
    if _kinds(step) not in (["worktree", "commit"], ["worktree", "changelog"], ["changelog", "changelog entry"]):
        return False


@first("GivenDoes", "has")
def has_given(step):
    """`the task t1 has the changelog entry c1`."""
    if _kinds(step) != ["task", "changelog entry"]:
        return False
    (_, task), (_, entry) = parts(step)
    world(step)["entries"][task] = entry


def _branch(step, name, item):
    return "%s-%s" % (T.batch_name(step, name), B.ident(item))


def _commit(step, name, item, texts, said):
    """The files `texts` ({path: its text, or what makes it of the one there}) committed on the item's branch; the sha."""
    b, top = B.ident(item), T.outside(step) / ("parked-%s" % B.ident(item))
    T.git(step, "worktree", "add", "-q", str(top), _branch(step, name, item))
    for rel, text in texts.items():
        path = top / W.prefix(step.repo) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text(path.read_text()) if callable(text) else text)
    T.git(step, "add", "-A", cwd=top)
    T.git(step, "commit", "-q", "-m", "%s\n\nItem: %s" % (said, b), cwd=top)
    sha = T.git(step, "rev-parse", "HEAD", cwd=top).strip()
    T.git(step, "worktree", "remove", "--force", str(top))
    return sha


def _submit(step, name):
    """The batch submitted, and its plan put back to `building`, as a review with a finding leaves it."""
    done = step.run("work", "batch", "review", T.batch_name(step, name), env=T.env(step), timeout=120)
    assert done.returncode == 0, (done.stdout, done.stderr)
    plan = step.repo / T.plan_rel(step, name)
    plan.write_text(plan.read_text().replace("\nstatus: in-review\n", "\nstatus: building\n"))
    W.init(step.repo)


def _pushed(step):
    return T.git(step, "ls-remote", "origin", "refs/heads/%s" % T.batch_name(step, "b1")).split()[0]


def _show(step, rel):
    return T.git(step, "show", "%s:./%s" % (_pushed(step), rel))


def _said(change):
    return "changed by %s" % change


def _beside(step, name):
    """r44, r46: each kept change its own line of the file, in its item's branch."""
    for k, (change, item) in enumerate(world(step)["cites"].items()):
        line = "line %d\n" % (1 + 4 * k)
        step.context["commits"][change] = _commit(step, name, item, {
            BESIDE: lambda text, line=line, change=change: text.replace(line, "%s\n" % _said(change))}, change)
    _submit(step, name)
    held = _show(step, BESIDE)
    assert all(_said(change) in held for change in world(step)["cites"]), held


def _entered(step, name):
    """r45: the changelog entry of the item's task, and one of the item in the batch beside it."""
    tasks = step.context["given"]["task"]
    world(step)["entries"].update({t: "beside" for t in tasks if t not in world(step)["entries"]})
    for task, entry in world(step)["entries"].items():
        rel = C.entry_rel(step.repo, T.batch_name(step, name), T.task_id(step, task))
        _commit(step, name, tasks[task]["item"], {rel: C.text_of(entry)}, "the changelog entry")
    _submit(step, name)
    held = _show(step, C._rel(step.repo, plugin_home.CHANGELOG))
    assert all(C.text_of(e).strip() in held for e in world(step)["entries"].values()), held


def _needing(step, name):
    """r47: each file the parked item's kept change adds, added alike by another item, then changed by that item."""
    clash, by = world(step)["conflicts"], world(step)["cites"]
    parked = by[next(iter(set(clash.values())))]
    files = {change: "src/needs-%s.txt" % change for change in clash}
    for change, rel in files.items():
        step.context["commits"][clash[change]] = _commit(step, name, parked, {rel: "added\n"}, clash[change])
        _commit(step, name, by[change], {rel: "added\n"}, change)
    _submit(step, name)
    for change, rel in files.items():
        step.context["commits"][change] = _commit(step, name, by[change], {rel: "%s\n" % _said(change)}, change)
    _submit(step, name)
    assert all(_said(change) in _show(step, rel) for change, rel in files.items())


def parked(step, name):
    """T.AFTER_BATCH: the batch submitted with every item in it, then the parked item parked."""
    if not mine(step):
        return
    waits = [i for i in step.context["given"]["item"] if T.status_of(step, i) == "needs-input"]
    for item in waits:
        B.write_item(step, item, status="in-batch")
    W.init(step.repo)
    {"r44": _beside, "r46": _beside, "r45": _entered, "r47": _needing}[(GROUPS & _tags(step)).pop()](step, name)
    for item in waits:
        done = step.run("work", "batch", "park", T.batch_name(step, name), B.ident(item), "--question", "Which?",
                        env=T.env(step), timeout=120)
        assert done.returncode == 0, (done.stdout, done.stderr)
    world(step)["heads"] = {i: T.git(step, "rev-parse", _branch(step, name, i)) for i in waits}
    world(step)["head"] = T.git(step, "rev-parse", T.batch_name(step, name))


T.AFTER_BATCH.append(parked)


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


def keeps(step):
    """`the batches service keeps the workspace w3`, `the branch b2`, `the changelog c3`: the submit done, and the
    parked item's branch where it was."""
    if _kinds(step)[-1] not in ("worktree", "branch", "git branch", "changelog"):
        return False
    _done(step)
    for item, head in world(step)["heads"].items():
        assert T.git(step, "rev-parse", _branch(step, "b1", item)) == head, (step.text, item)


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    first("ThenDoes", _verb)(keeps)


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the workspace w3`: its branch, pushed as it is; `the workspace w1 has the branch b2`: the
    parked item's branch, holding its kept change."""
    _done(step)
    if _kinds(step) == ["batch", "worktree"]:
        assert _pushed(step) == T.git(step, "rev-parse", T.batch_name(step, "b1")).strip(), step.text
    elif _kinds(step)[0] == "worktree":
        for change, item in world(step)["cites"].items():
            assert _said(change) in T.git(step, "show", "%s:./%s" % (_branch(step, "b1", item), BESIDE)), step.text
    else:
        return False


@first("ThenDoes", "holds")
def holds(step):
    """`the workspace w2 holds the kept change k2`: its line, and the file its item's build added."""
    if _kinds(step) != ["worktree", "commit"]:
        return False
    _done(step)
    change = parts(step)[1][1]
    b = B.ident(world(step)["cites"][change])
    assert _said(change) in _show(step, BESIDE) and _show(step, "src/%s.txt" % b) == "built %s\n" % b, step.text
    gone = [c for c, i in world(step)["cites"].items() if i in world(step)["heads"]]
    assert gone and not any(_said(c) in _show(step, BESIDE) for c in gone), (step.text, gone)


@first("ThenDoesNot", "holds")
def holds_not(step):
    """`the workspace w3 does not hold the kept change k1`: neither its line nor the file its item's build added;
    `the changelog c3 does not hold the changelog entry c1`: not its text, the other item's kept."""
    _done(step)
    name = parts(step)[1][1]
    if _kinds(step) == ["worktree", "commit"]:
        built = "src/%s.txt" % B.ident(world(step)["cites"][name])
        files = T.git(step, "ls-tree", "-r", "--name-only", _pushed(step)).splitlines()
        assert BESIDE in files and built not in files and _said(name) not in _show(step, BESIDE), (step.text, files)
        assert "line 1\n" in _show(step, BESIDE), step.text
    elif _kinds(step) == ["changelog", "changelog entry"]:
        text = _show(step, C._rel(step.repo, plugin_home.CHANGELOG))
        assert C.text_of(name).strip() not in text and text.count(C.text_of("beside").strip()) == 1, (step.text, text)
    else:
        return False


@first("ThenDoes", "name")
@first("ThenDoesNot", "name")
def names(step):
    """The refusal names the item by its label, and the batch's branch is where it was; of the reason,
    batches_handlers' check of a refusal's words."""
    if _kinds(step)[-1] != "item":
        return False
    done, name = step.context["result"], parts(step)[1][1]
    assert done.returncode == 1, (step.text, done.returncode, done.stdout, done.stderr)
    assert (step.context["says"][name] in done.stderr) == (step.template == "ThenDoes"), (step.text, done.stderr)
    assert T.git(step, "rev-parse", T.batch_name(step, "b1")) == world(step)["head"], step.text
