"""Handlers of a capability still in requirement groups (i1769): checking r239, items r177 and batches r523, each a
handler tried before the others of its key that takes only a step of one of those scenarios (`mine`). The capability c1
is `ledger`, one requirement in the group `g1`, written at the When beside a specification that is otherwise sound: of
checking the domain-model fixture (checking_handlers_ungrouped's `build`), whose `spec check` this module runs; of items
and batches readiness_world's codified one, committed, where the item holds a line that passes the bar and the key's
other handlers run `work ready` or `work batch start`. The Thens read the refusal: it names the capability and
`shop migrate upgrade`, and nothing was changed."""
import sys

from plumbing import layout

W, B, F = (sys.modules[name] for name in ("shop_work_queue_world", "shop_backlog_world", "shop_world_four"))
IDS = {"checking": "r239", "items": "r177", "batches": "r523"}
NAME, SHOWN = "ledger", "still in requirement groups: ledger"
UPGRADE = "shop migrate upgrade"
CAPABILITY = """---
id: capability/%s/ledger
kind: capability
title: Ledger
narrator: the person
group: guarantees
language: codified-2
retired: []
---

# Ledger

## Behaviour

### [g1] %s
- [r1] %s
"""
NOTES = ("example.org/fixture/domain-model", "A note labelled is archived",
         "When the person labels a note with a tag, the notes service shall archive the note.")
QUEUE = ("ex.com/prod/ctx", "An initiative fulfils a request", "An initiative always fulfils a request.")


def mine(step):
    """The capability whose scenario of `IDS` the step is of, or None."""
    vocab = sys.modules["vocab"]
    found, stem = vocab.vocab4.requested.scenario(step.request.node), vocab.origin(step.request.node)
    return stem if found is not None and IDS.get(stem) in found.tags else None


def first(template, term):
    """The handler put first in its key's chain, of the three capabilities."""
    def mark(fn):
        F.four(template, term, *IDS)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _said(fn):
    """`fn` for a `local` handler's key and for a chain's: checking's steps are read by the one, batches' by the other."""
    for kind in ("requirement", "capability", "requirement group"):
        W.local("GivenK", kind)(fn)
        first("GivenK", kind)(fn)
    W.local("GivenDoes")(fn)
    first("GivenDoes", "has")(fn)
    return fn


@_said
def given(step):
    """a requirement r2, a capability c1 that has it, a requirement group r1 that has it: `ledger`, which the When
    writes; an item, its status and a batch are the other handlers'."""
    if not mine(step) or step.template == "GivenDoes" and step.term != "has":
        return False
    if step.kind == "capability":
        step.context["grouped"] = step.names[0]
    return None


def _write(step, words):
    lay = layout.located(step.repo)
    lay.capability(NAME).write_text(CAPABILITY % words)
    step.context.setdefault("says", {})[step.context["grouped"]] = NAME


def _module(name):
    return next(m for m in list(sys.modules.values()) if (getattr(m, "__file__", None) or "").endswith(name))


@W.local("WhenRuns")
def validates(step):
    """`spec check` on the fixture, which passes without the capability in groups, then with it."""
    if mine(step) != "checking":
        return False
    _module("checking_handlers_ungrouped.py").build(step)
    sound = step.run("spec", "check")
    assert sound.returncode == 0, sound.stdout + sound.stderr
    _write(step, NOTES)
    annotated = step.run("spec", "annotate")
    assert annotated.returncode == 0, annotated.stdout + annotated.stderr
    step.context["result"] = step.run("spec", "check")
    return None


def _readied(step):
    """The item's line and the capability written and committed, before the key's other handlers run the command."""
    R = sys.modules["shop_readiness_world"]
    R.give_lines(step, "i1", R.PASSING)
    _write(step, QUEUE)
    W.init(step.repo)


@W.local("WhenRuns")
def readies(step):
    if mine(step) == "items":
        _readied(step)
    return False


@first("WhenRuns", "`work batch start`")
def opens(step):
    if mine(step) == "batches":
        _readied(step)
    return False


def _refused(step):
    done = step.context["result"]
    assert done.gave("refused"), (done.outcome, done.stdout, done.stderr)
    return done


@W.local("ThenDoes")
@W.local("ThenExitsErr")
@first("ThenDoes", "refuse")
@first("ThenDoes", "refuses")
@first("ThenDoes", "name")
@first("ThenDoes", "names")
def refuses(step):
    """the service refuses this request: no commit is made, no file changed, no batch written; the service names the capability c1:
    the refusal names `ledger` as still in requirement groups, and `shop migrate upgrade`."""
    capability = mine(step)
    if not capability:
        return False
    done = _refused(step)
    if step.term in ("name", "names"):
        assert step.names == [step.context["grouped"]], step.names
        assert SHOWN in done.stderr and UPGRADE in done.stderr, done.stderr
    elif capability != "checking":
        assert not W.git(step.repo, "status", "--porcelain").strip(), step.text
        assert W.git(step.repo, "log", "-1", "--format=%s").strip() == "the scenario's repository", step.text
        assert not list(layout.located(step.repo).batches.glob("*/plan.md")), step.text
    return None
