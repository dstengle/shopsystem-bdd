"""Handlers of batches' scenarios of the lint command and the audit command the batch brief gives each task (r383,
r384, i1432; r388, i1437), each taking only a step of a scenario of its groups (`mine`), first in its key's chain.

The settings file that holds the layout rule (or none) is batches_handlers_layout's; `work batch start` is run (the
world's When) and the Thens read the brief it wrote: under the task, a line `- Lint command (in the worktree):`
whose command is the plugin's `shop tools check` with the task's worktree as its `--root` and the batch's base
revision (its plan's `forked_from`) as its `--base`, no variable; with no layout rule, no such line anywhere. The
audit command likewise: a line `- Audit command (in the worktree):` whose command is the plugin's `shop features
vocab --check` with the task's worktree as its `--root`, no variable."""
import re
import shlex
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g383", "g384", "g388"}
LINE = re.compile(r"^- Lint command \(in the worktree\): `([^`]+)`$", re.MULTILINE)
# a command the brief names under a task: (its line's label, the words of the plugin's `shop` it runs)
COMMANDS = {"lint command": ("Lint command", ["tools", "check"]),
            "audit command": ("Audit command", ["features", "vocab", "--check"])}


def _line(kind):
    return re.compile(r"^- %s \(in the worktree\): `([^`]+)`$" % COMMANDS[kind][0], re.MULTILINE)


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


def _lint(step):
    return step.context.setdefault("lint", {})


def _brief(step):
    """The text of the one batch brief the run wrote, the run having succeeded."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    written = list(layout.located(step.repo).worktrees.glob("batch-*-driver/brief.md"))
    assert len(written) == 1, (step.text, written)
    return written[0].read_text()


def _option(words, name):
    assert words.count(name) == 1, (name, words)
    return words[words.index(name) + 1]


@first("GivenK", "audit command")
@first("GivenK", "lint command")
def given_lint(step):
    """A lint command or an audit command: what the brief holds, read by the Thens."""
    if not mine(step):
        return False


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the task t1`: the brief holds the task's section; `the task t1 has the workspace w1`: the
    worktree its section names, made by `work batch start`; `the batch b1 has the base revision b3`: its plan's
    `forked_from`, the `--base` of the lint command the task's section holds."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) == ("batch", "task"):
        tasks = _brief(step).split("\n## Tasks\n", 1)[1].split("\n## ", 1)[0].split("\n### ")[1:]
        assert len(tasks) == 1, (step.text, tasks)
        _lint(step)["task"] = tasks[0]
    elif k1 == "task" and k2 in ("workspace", "worktree"):
        tree = re.search(r"^- Worktree: (\S+) \(made by", _lint(step)["task"], re.MULTILINE).group(1)
        assert Path(tree).is_dir(), (step.text, tree)
        _lint(step)[n2] = tree
    elif (k1, k2) == ("batch", "base revision"):
        forked = T.plan_field(step, "b1", "forked_from")
        assert forked and forked == _lint(step)[n2], (step.text, forked, _lint(step))
        words = _lint(step)["words"]
        assert _option(words, "--base") == forked, (step.text, words)
    else:
        return False


@first("ThenDoes", "holds")
def holds(step):
    """`the lint command l2 holds the workspace w1`: the task's section holds one lint command, the plugin's `shop
    tools check`, no variable, whose `--root` is the task's worktree; `the audit command a1 holds the workspace w1`
    likewise one audit command, the plugin's `shop features vocab --check`; `the batch brief b2 holds the lint command
    l2`: that line is the brief's; `the batch brief b2 holds no lint command`: no line of the brief is one."""
    if not mine(step):
        return False
    if step.text.endswith("holds no lint command"):
        assert not LINE.search(_brief(step)) and "tools check" not in _brief(step), step.text
        return None
    (k1, n1), (k2, n2) = parts(step)
    if k1 in COMMANDS and k2 in ("workspace", "worktree"):
        found = _line(k1).findall(_lint(step)["task"])
        assert len(found) == 1, (step.text, _lint(step)["task"])
        words = shlex.split(found[0])
        said = COMMANDS[k1][1]
        assert words[1:2 + len(said)] == [str(plugin_home.script("shop")), *said], (step.text, words)
        assert not any(re.match(r"[A-Za-z_][A-Za-z0-9_]*=", w) or "$" in w for w in words), (step.text, words)
        assert _option(words, "--root") == _lint(step)[n2], (step.text, words)
        _lint(step).update({"line": found[0], "words": words, n1: (k1, found[0])})
    elif k1 == "batch brief" and k2 in COMMANDS:
        label, line = COMMANDS[k2][0], _lint(step)[n2][1]
        assert "- %s (in the worktree): `%s`" % (label, line) in _brief(step), step.text
    else:
        return False


@first("ThenDoes", "keep")
def keeps(step):
    """`the batches service keeps the base revision b3`: the batch's plan names the commit the batch forked from, a
    commit of the repository."""
    if not (mine(step) and parts(step)[1][0] == "base revision"):
        return False
    forked = T.plan_field(step, "b1", "forked_from")
    assert forked and T.git(step, "cat-file", "-t", forked).strip() == "commit", (step.text, forked)
    _lint(step)[parts(step)[1][1]] = forked
