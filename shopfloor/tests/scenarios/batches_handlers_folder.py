"""Handlers of batches' scenarios of the folder a task's test invocation and chore check name (r391, r393, r434,
i1456), each taking only a step of a scenario of its groups (`mine`), first in its key's chain.

`work batch start` is run (the world's When) and the Thens read the brief it wrote, or `work batch resume` and the
Thens read what it printed: under the task, its worktree (`- Worktree:` of its section, or `running in <tree>` of its
line), the acceptance tests `- Acceptance tests (in the worktree): ...`, the plugin's `shop features test` whose
`--root` is the task's worktree, no variable, and the chore check `Chore check: ...`, the chore's own check run in the
task's worktree, `cd <worktree> && <check>`."""
import re
import shlex
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g391", "g393", "g434"}
TESTS = re.compile(r"^- Acceptance tests \(in the worktree\): `([^`]+)`$", re.MULTILINE)
CHECK = re.compile(r"Chore check: `(.+?)`(?:;|$)", re.MULTILINE)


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


def _seen(step):
    return step.context.setdefault("folder", {})


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    return done


def _brief(step):
    """The text of the one batch brief the run wrote."""
    _done(step)
    written = list(layout.located(step.repo).worktrees.glob("batch-*-driver/brief.md"))
    assert len(written) == 1, (step.text, written)
    return written[0].read_text()


def _resumed(step):
    """Whether the run was `work batch resume`: its output names a running task's worktree."""
    return " running in " in _done(step).stdout


def _task_text(step):
    """What the run gives the scenario's item's task: its section of the brief, or its line of the resume's output."""
    item = '%s "' % B.ident(T.named(step, "item")[0])
    if _resumed(step):
        lines = [l for l in _done(step).stdout.splitlines() if " running in " in l]
    else:
        lines = _brief(step).split("\n## Tasks\n", 1)[1].split("\n## ", 1)[0].split("\n### ")[1:]
    lines = [l for l in lines if item in l.splitlines()[0]]
    assert len(lines) == 1, (step.text, lines)
    return lines[0]


@first("GivenK", "chore check")
def given_check(step):
    """A chore check: what the run gives the task, read by the Thens."""
    if not mine(step):
        return False


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the task t1`: the brief holds one task's section; `the task t1 has the workspace w1`: the
    worktree that section (or the resume's line of the task) names, a folder `work batch start` or `resume` made."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("batch", "task"):
        _task_text(step)
    elif k1 == "task" and k2 in ("workspace", "worktree"):
        text = _task_text(step)
        found = re.search(r"^- Worktree: (\S+) \(made by", text, re.MULTILINE) or re.search(r" running in (\S+) on ",
                                                                                              text)
        tree = found and Path(step.repo, found.group(1)).resolve()       # the resume's is relative to its folder
        assert tree and tree.is_dir(), (step.text, text)
        _seen(step)[n2] = str(tree)
    else:
        return False


def _check(step, name):
    found = CHECK.findall(_task_text(step))
    assert len(found) == 1, (step.text, _task_text(step))
    _seen(step)[name] = ("chore check", found[0])


def _tests(step, name):
    found = TESTS.findall(_task_text(step))
    assert len(found) == 1, (step.text, _task_text(step))
    _seen(step)[name] = ("test invocation", found[0])
    step.context.setdefault("brief_command", {})[name] = found[0]      # batches_handlers_venv's brief holds it


@first("ThenPrints", "`work`")
def returns(step):
    """`the batches service returns the chore check c2` (as the CLI's handlers read it, `work` prints it): the
    resume's line of the running task holds one."""
    if not (mine(step) and parts(step)[-1][0] == "chore check"):
        return False
    _check(step, parts(step)[-1][1])


@first("ThenDoes", "keep")
def keeps(step):
    """`the batches service keeps the chore check c2` (the test invocation t2): the task's section of the brief holds
    one."""
    if not (mine(step) and parts(step)[-1][0] in ("chore check", "test invocation")):
        return False
    kind, name = parts(step)[-1]
    (_check if kind == "chore check" else _tests)(step, name)


@first("ThenDoes", "holds")
def holds(step):
    """`the chore check c2 holds the workspace w1`: the chore's own check run in the task's worktree, `cd <worktree>
    && <check>`; `the test invocation t2 holds the workspace w1`: the plugin's `shop features test` whose `--root` is
    the task's worktree, no variable; `the batch brief b2 holds the chore check c2`: its line is the brief's."""
    if not mine(step):
        return False
    (k1, n1), (k2, n2) = parts(step)
    if k1 == "chore check" and k2 in ("workspace", "worktree"):
        said = _seen(step)[n1][1]
        words = shlex.split(said)
        assert words[0] == "cd" and words[2] == "&&", (step.text, said)
        assert Path(words[1]).is_absolute() and str(Path(words[1]).resolve()) == _seen(step)[n2], (step.text, said)
        chores = step.context["chores"]
        assert len(chores) == 1 and said.endswith("&& " + next(iter(chores.values()))["check"]), (step.text, said)
    elif k1 == "test invocation" and k2 in ("workspace", "worktree"):
        words = shlex.split(_seen(step)[n1][1])
        assert words[1:4] == [str(plugin_home.script("shop")), "features", "test"], (step.text, words)
        assert not any(re.match(r"[A-Za-z_][A-Za-z0-9_]*=", w) or "$" in w for w in words), (step.text, words)
        assert words.count("--root") == 1, (step.text, words)
        root = Path(words[words.index("--root") + 1])
        assert root.is_absolute() and str(root.resolve()) == _seen(step)[n2], (step.text, words)
    elif k1 == "batch brief" and k2 == "chore check":
        assert "Chore check: `%s`" % _seen(step)[n2][1] in _brief(step), step.text
    else:
        return False
