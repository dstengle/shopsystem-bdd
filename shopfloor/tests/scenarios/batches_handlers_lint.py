"""Handlers of batches' scenario of the lint check and the audit check no batch brief gives (r442, i1464), each taking
only a step of a scenario of its group (`mine`), first in its key's chain. The lint check's Given holds the layout rule
in the world's settings file, where a finish lints; `work batch start` is run (the world's When) and the Thens read the
brief it wrote, which names neither `shop tools check` nor `shop features vocab --check` in any task's section."""
import sys
from pathlib import Path

from plumbing import layout

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
parts = F.parts
GROUPS = {"g442"}
CHECKS = {"lint check": ("tools check", "Lint command"), "audit check": ("vocab --check", "Audit command")}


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


def _brief(step):
    """The text of the one batch brief the run wrote, the run having succeeded."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    written = list(layout.located(step.repo).worktrees.glob("batch-*-driver/brief.md"))
    assert len(written) == 1, (step.text, written)
    return written[0].read_text()


def _none(step, check):
    text = _brief(step)
    assert "\n### t1 " in text and not [said for said in CHECKS[check] if said in text], (step.text, text)


@first("GivenK", "lint check")
def given_lint(step):
    """A lint check: the settings hold the layout rule, with which a task's change is linted."""
    if not mine(step):
        return False
    step.context["delivery"] = step.context.get("delivery", T.DELIVERY) + '\n[code]\nrules = ["layout"]\n'


@first("GivenK", "audit check")
def given_audit(step):
    """An audit check: what a brief could hold, read by the Thens."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
def given_holds(step):
    """`the batch brief b2 holds the audit check a1`: the check a brief kept with it would hold."""
    if not (mine(step) and parts(step)[1][0] == "audit check"):
        return False


@first("ThenDoes", "holds")
def holds(step):
    """`the batch brief b2 holds no lint check`: no line of the brief gives one."""
    if not (mine(step) and step.text.endswith("holds no lint check")):
        return False
    _none(step, "lint check")


for _verb in sys.modules["vocab"].vocab4.requested.KEEPS:
    @first("ThenDoesNot", _verb)
    def keeps_not(step):
        """`the batches service does not keep the audit check a1`: no line of the brief it kept gives one."""
        if not (mine(step) and parts(step)[1][0] == "audit check"):
            return False
        _none(step, "audit check")
