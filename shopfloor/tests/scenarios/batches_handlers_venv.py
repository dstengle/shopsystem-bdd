"""Handlers of the virtual environment a batch's tests run by (b449, batches r77, reviews r6): "the worktree w1 holds
the virtual environment v1", a task's workspace (its worktree) or the batch's (the checkout the batch is run from)
holding `.venv/bin/python`, ignored by git. `.shop/delivery.toml` names no `[batch] tests`, so `work` runs its
default `python3 -m pytest ...`; the virtual environment's python is a stand-in that runs that pytest with a test
that passes (the scenario that succeeds in the workspace, or one of its own), while `python3` on PATH, run in the
world's repository with no tests, does not pass.

The base checkout's (b940, batches r209, r427, r435, r436): the stand-in at its `.venv` or `venv`, none in the workspace; a test
invocation of the settings file that begins with `.venv/bin/python`, or with a variable the stand-in fails without; and
the Thens that the acceptance tests the batch brief gives an item begin with the stand-in's whole path."""
import re
import shlex
import sys

from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
CHECKOUT = "this base checkout"
PYTEST = "-m pytest -q -p work_items"
VARIABLE, VALUE = "NOTES_SHELF", "top shelf"


@four("GivenDoes", "holds", *BOTH)
def holds_venv(step):
    (k1, workspace), (k2, _) = parts(step)
    if k1 != "worktree" or k2 != "virtual environment":
        return False
    step.context["venv"] = workspace
    step.context["delivery"] = ""


@four("GivenDoes", "holds", *BOTH)
def checkout_holds_venv(step):
    """The base checkout holds the virtual environment (`.venv`), or `venv` (`the `venv` virtual environment`), which
    is made there."""
    if step.subject != CHECKOUT:
        return False
    step.context["venv"] = CHECKOUT
    code = re.search(r"`([^`]+)`", step.nps[0])
    step.context["venv_at"] = code.group(1) if code else ".venv"


@four("GivenDoesNot", "holds", *BOTH)
def checkout_holds_not(step):
    """The base checkout does not hold `.venv`: none is made there."""
    if step.subject != CHECKOUT:
        return False
    assert re.fullmatch(r"(?:the )?`\.venv`(?: virtual environment)?", step.nps[0]) and len(step.nps) == 1, step.text
    assert step.context["venv_at"] == "venv", step.text


@four("GivenDoes", "holds", *BOTH)
def holds_no_venv(step):
    """The workspace holds no virtual environment, which `make_venv` checks before the run."""
    if step.nps != ["no virtual environment"]:
        return False
    step.context["bare_workspace"] = parts(step)[0][1]


@four("GivenDoes", "holds", *BOTH)
def test_command_holds(step):
    """The test invocation begins with the virtual environment's python, named as in the checkout, or with a variable."""
    (k1, command), (k2, _) = parts(step)
    if k1 != "test invocation" or k2 not in ("virtual environment", "variable"):
        return False
    step.context["test_command"] = {command: ".venv/bin/python %s" % PYTEST if k2 == "virtual environment" else
                                    "%s='%s' python3 %s" % (VARIABLE, VALUE, PYTEST)}
    step.context["variable_held"] = k2 == "variable"


@four("GivenDoes", "holds", *BOTH)
def settings_hold(step):
    """The settings file holds the test invocation as `[batch] tests`."""
    (k1, _), (k2, command) = parts(step)
    if (k1, k2) != ("settings file", "test invocation"):
        return False
    step.context["venv_delivery"] = '[batch]\ntests = "%s"\n' % step.context["test_command"][command]


@four("GivenK", "virtual environment", *BOTH)
@four("GivenK", "test invocation", *BOTH)
@four("GivenK", "variable", *BOTH)
def given_venv(step):
    """The virtual environment, made where a workspace holds it; a test invocation, a variable, what a later step says."""


def tree_of(step, workspace):
    """The directory of a workspace: its task's worktree, else the checkout."""
    task = step.context.get("git_branches", {}).get(workspace, {}).get("task")
    if task is None:
        return step.repo
    found = step.context["given"]["task"][task]
    return step.repo / ".shop" / "worktrees" / ("%s-%s" % (T.batch_name(step, found["batch"]), T.task_id(step, task)))


def make_venv(step):
    if "venv" not in step.context:
        return
    test = T.outside(step) / "passing" / "test_passing.py"
    if not step.context.get("passing"):
        test = T.outside(step) / "venv" / "test_venv.py"
        test.parent.mkdir(exist_ok=True)
        test.write_text("def test_venv():\n    pass\n")
    python = tree_of(step, step.context["venv"]) / step.context.get("venv_at", ".venv") / "bin" / "python"
    python.parent.mkdir(parents=True, exist_ok=True)
    needs = '[ "$%s" = "%s" ] || exit 3\n' % (VARIABLE, VALUE) if step.context.get("variable_held") else ""
    python.write_text('#!/bin/sh\n%sexec %s "$@" -p no:cacheprovider %s\n' % (needs, shlex.quote(sys.executable),
                                                                              shlex.quote(str(test))))
    python.chmod(0o755)
    exclude = step.repo / ".git" / "info" / "exclude"
    exclude.parent.mkdir(exist_ok=True)
    with exclude.open("a") as out:
        out.write("/.venv/\n/venv/\n")
    if "bare_workspace" in step.context:
        bare = tree_of(step, step.context["bare_workspace"])
        assert bare != step.repo and not any((bare / v).exists() for v in (".venv", "venv")), bare


T.BEFORE_RUN.append(make_venv)


def brief_command(step):
    """The acceptance tests the run's batch brief gives the scenario's item, the run having succeeded."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    written = list((step.repo / ".shop" / "worktrees").glob("batch-*-driver/brief.md"))
    assert len(written) == 1, (step.text, written)
    item = '%s "' % B.ident(T.named(step, "item")[0])
    task = next(t for t in written[0].read_text().split("\n### ") if item in t.splitlines()[0])
    return re.search(r"- Acceptance tests \(in the worktree\): `([^`]+)`", task).group(1)


@four("ThenDoes", "holds", *BOTH)
def brief_command_holds(step):
    """The test invocation, the acceptance tests the run's batch brief gives the scenario's item, begins with the
    checkout's virtual environment's python, its whole path."""
    (k1, command), (k2, _) = parts(step)
    if (k1, k2) != ("test invocation", "virtual environment"):
        return False
    given = brief_command(step)
    assert shlex.split(given)[0] == str(step.repo.resolve() / ".venv" / "bin" / "python"), (step.text, given)
    step.context["brief_command"] = {command: given}


@four("ThenDoes", "holds", *BOTH)
def brief_command_holds_no_variable(step):
    """The test invocation, the acceptance tests the run's batch brief gives the scenario's item, holds no variable: no
    word of it sets one (`NAME=value`) or reads one (`$`), so a session granted its interpreter runs it as it is, and
    it still runs the item's scenarios with the plugin's pytest plugin (`-p work_items` by a shop command)."""
    (k1, command) = parts(step)[0]
    if k1 != "test invocation" or step.nps != ["no variable"]:
        return False
    given = brief_command(step)
    words = shlex.split(given)
    assert not any(re.match(r"[A-Za-z_][A-Za-z0-9_]*=", w) or "$" in w for w in words), (step.text, given)
    assert words[1:4] == [str(plugin_home.script("shop")), "features", "test"], (step.text, given)
    step.context["brief_command"] = {command: given}


@four("ThenDoes", "holds", *BOTH)
def brief_holds_command(step):
    """The batch brief the run wrote holds the test invocation."""
    (k1, brief), (k2, command) = parts(step)
    if (k1, k2) != ("batch brief", "test invocation"):
        return False
    rel = W.node_rel(step.context, brief)
    assert rel, (step.text, "no batch brief was written")
    assert "`%s`" % step.context["brief_command"][command] in (step.repo / rel).read_text(), step.text
