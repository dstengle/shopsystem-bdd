"""Handlers of batches' scenarios of a task whose changelog entry mentions a retired command (r387, r386, i1436), each
taking only a step of a scenario of their groups (`mine`), first in its key's chain. A retired command is one the
plugin lists (plugin_retired), the n-th Given's the n-th of `COMMANDS`; a changelog entry that mentions it names it in
its text. Under `work batch done` (g387), once the batch is made the running task's branch holds one more commit,
citing its item, that adds its entry, `batch-1-t<k>.md` in the changelog entries' folder (batches_handlers_changelog's
`entry_rel`); the Thens read the retired command and the entry in what `work batch done` refused. Of a repair (g386)
the refused finish is batches_handlers_route_repair's, its envelope naming the entry."""
import sys
from pathlib import Path

import plugin_retired

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
B = sys.modules["shop_backlog_world"]
parts = F.parts
GROUPS = {"g387", "g386"}
COMMANDS = ("work start", "work run", "work retry")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("retired", {"commands": {}, "entries": {}, "of": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _changelog():
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_changelog.py"))


@first("GivenK", "retired command")
def given_command(step):
    """`a retired command r1`: the next of `COMMANDS`, each one the plugin lists as retired."""
    if not mine(step):
        return False
    commands = world(step)["commands"]
    commands[step.names[0]] = COMMANDS[len(commands)]
    assert commands[step.names[0]] in plugin_retired.RETIRED, (step.text, commands)


@first("GivenK", "changelog entry")
def given_entry(step):
    """`a changelog entry c1`: made by what the Givens say of it."""
    if not mine(step):
        return False
    world(step)["entries"][step.names[0]] = []


@first("GivenDoes", "has")
def given_has(step):
    """`the task t1 has the changelog entry c1`: the entry is the task's, committed on its branch once it is made."""
    if not mine(step):
        return False
    (k1, task), (k2, entry) = parts(step)
    if (k1, k2) != ("task", "changelog entry"):
        return False
    world(step)["of"][task] = entry


@first("GivenDoes", "mention")
def given_mentions(step):
    """`the changelog entry c1 mentions the retired command r1`: the entry's text names the command."""
    if not mine(step):
        return False
    (k1, entry), (k2, command) = parts(step)
    if (k1, k2) != ("changelog entry", "retired command"):
        return False
    world(step)["entries"][entry].append(world(step)["commands"][command])


def text_of(commands):
    return "- **a change**: run `shop %s` to go on.\n" % "`, `shop ".join(commands)


def entry_rel(step, task):
    """The changelog entry of the task `task` (the Given's name) of the batch, as text from the repository."""
    n = T.batch_name(step, step.context["given"]["task"][task]["batch"])
    return _changelog().entry_rel(step.repo, n, T.task_id(step, task))


def _entries(step, name):
    """Once the batch is made: each running task's changelog entry committed on its branch, citing its item."""
    if not mine(step) or "g387" not in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags:
        return
    n = T.batch_name(step, name)
    for task, entry in world(step)["of"].items():
        b = B.ident(step.context["given"]["task"][task]["item"])
        top = T.outside(step) / ("retired-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (n, b))
        tree = top / W.prefix(step.repo)
        rel = entry_rel(step, task)
        (tree / rel).parent.mkdir(parents=True, exist_ok=True)
        (tree / rel).write_text(text_of(world(step)["entries"][entry]))
        T.git(step, "add", "--", rel, cwd=tree)
        T.git(step, "commit", "-q", "-m", "the changelog entry of %s\n\nItem: %s" % (b, b), cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(_entries)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the retired command r1` / `the changelog entry c1`: refused, the command or the
    entry's path in what `work batch done` printed."""
    if not mine(step) or "result" not in step.context:
        return False
    kind, name = parts(step)[-1]
    if kind == "retired command":
        said = world(step)["commands"][name]
    elif kind == "changelog entry":
        said = entry_rel(step, next(t for t, e in world(step)["of"].items() if e == name))
    else:
        return False
    done = step.context["result"]
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)
