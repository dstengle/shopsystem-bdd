"""upgrades' upgrade to 0.53.0 that names each status gate (r52, b3), each handler a `local` of work_queue_world's table
taken before migration-tools' own, of upgrades' g52 alone (`mine`): the given block's CI workflow
`.github/workflows/check.yml` is the tracked file t1, its step `shop spec check && echo checked` the status gate s1.
The Thens read what `migrate upgrade` printed, the gate named by path and line with the outcome gate in its place, and
its one commit: the workflow left byte for byte and out of it."""
import sys
from pathlib import Path

from scenarios import migration_tools_handlers as M
from scenarios import requested

local = M.local
FILE, GATE = ".github/workflows/check.yml", "shop spec check && echo checked"
OUTCOME = "grep -qx 'outcome: passed'"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "upgrades" and "g52" in found.tags
            and M.migration(step))


for _kind in ("status gate", "tracked file"):
    local("GivenK", _kind)(lambda step: None if mine(step) else False)


@local("GivenDoes")
def holds(step):
    """`the tracked file t1 holds the status gate s1`: the workflow's step of the given block."""
    if not mine(step):
        return False
    assert step.term in ("hold", "holds") and GATE in M.held(step)[FILE], step.text
    return None


def committed(step):
    """The paths of the upgrade's one commit."""
    assert step.context["done"].returncode == 0, M.said(step)
    old = step.context["old"]
    assert len(old.git("log", "--oneline").stdout.splitlines()) == step.context["commits"] + 1
    return old.git("show", "--name-only", "--format=", "HEAD").stdout.split()


def named(step):
    """The lines `migrate upgrade` printed that name the workflow by path and line."""
    line = [held.strip() for held in M.held(step)[FILE].splitlines()].index("- run: " + GATE) + 1
    return [said for said in M.said(step).splitlines() if "%s:%d:" % (FILE, line) in said]


def then(step, kept):
    """`returns the tracked file t1`, `returns the status gate s1`: named by path and line in what `migrate upgrade`
    printed, the gate's line with the outcome gate in its place; `keeps the tracked file t1`: byte for byte, out of the
    commit. "returns" is tried as printed and as written, "keeps" as written, so a written one is named and kept both."""
    if not mine(step):
        return False
    files = committed(step)
    if "status gate" in step.text:
        assert any(GATE in said and "shop spec check 2>&1 | " + OUTCOME in said for said in named(step)), M.said(step)
    else:
        assert "tracked file" in step.text and named(step), (step.text, M.said(step))
    if kept:
        assert step.term in requested.KEEPS, step.text
        assert FILE not in files and M.read(step, FILE) == M.held(step)[FILE], files
    return None


local("ThenPrints")(lambda step: then(step, False))
local("ThenDoes")(lambda step: then(step, True))
