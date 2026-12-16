"""Context packages of a batch opened (batches r489, r490, i1656), first in their keys' chains: the dependency file
and the context package are analysis_tools_handlers_packages' Givens, the file written into the repository before the
world commits it, and the project's interpreter a stand-in (analysis_tools_world's) that `$VIRTUAL_ENV` names, which
lacks the package where it is `missing`. What `work batch start` prints is read for the package and the installation
of the toolchain."""
import sys
from pathlib import Path

import tools_grammar

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))

from scenarios import analysis_tools_handlers as h
from scenarios import analysis_tools_world as w

GROUPS = {"g489", "g490"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain, taking the scenarios of GROUPS alone."""
    def mark(fn):
        def taking(step):
            return fn(step) if mine(step) else False
        F.four(template, term, "backlog", "batches")(taking)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def held(step):
    """Before `work batch start`'s world is prepared: the dependency file in the repository, and `$VIRTUAL_ENV` the
    stand-in interpreter, with the context package as the Givens have it."""
    if not mine(step) or "context package" not in step.context:
        return
    for name, text in h.files(step).items():
        (step.repo / name).write_text(text, encoding="utf-8")
    env = T.outside(step) / "venv"
    w.fake(env, **h.stand_in(step))
    step.context.setdefault("env", {})["VIRTUAL_ENV"] = str(env)


if held not in T.BEFORE_START:
    T.BEFORE_START.append(held)


def said(step):
    done = step.context["result"]
    return done.stdout + done.stderr


def naming(step):
    """The lines of the output that name the context package."""
    package = step.context["context package"][2]
    return [line for line in said(step).splitlines() if package in line]


@first("ThenDoes", "name")
def names(step):
    """`the batches service names the context package c1`: one line names it, as one missing from the interpreter the
    tests run with; `... names the installation i1`: that line names the toolchain's installation."""
    lines = naming(step)
    assert len(lines) == 1 and "missing" in lines[0], (step.text, said(step))
    if any(np.startswith("the installation") for np in step.nps):
        assert tools_grammar.install_command() in lines[0], (step.text, lines)
        h.named(step)[step.names[-1]] = tools_grammar.install_command()


@first("ThenDoes", "has")
def has(step):
    """`this toolchain has the installation i1`: the installation named is `shop tools install`'s."""
    assert h.named(step)[step.names[-1]] == tools_grammar.install_command(), (step.text, h.named(step))


@first("ThenDoesNot", "name")
def names_not(step):
    """`the batches service does not name the context package c1`: the batch opened, and no line names it."""
    assert "driving instruction: " in said(step), (step.text, said(step))
    assert naming(step) == [], (step.text, said(step))
