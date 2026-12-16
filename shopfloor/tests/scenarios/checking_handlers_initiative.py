"""Handlers of checking's scenarios of a record or an observation about an initiative of the old system (r222, r223,
i1667), each a `work_queue_world.local` that takes only a step of its groups (`mine`). The Givens are taken as said;
the world is the domain-model fixture's specification, written at the When, with under its records:

- g222: the record r2 (r1, the record the Givens say concerns the initiative i1), `about:` the old system's
  initiative i1, an id of the frozen queue this repository no longer holds, and a record about the item b9, which it
  does not hold either, so that v10c is seen live;
- g223: the same of two entries of `observations.md`.

The When runs `spec check`; the Then reads the rows under `v10c`: one names the record about b9, none the one about the
initiative."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
GROUPS = {"g222", "g223"}
CONTEXT, RULE = "example.org/fixture/domain-model", "v10c"
ABOUT = {"on-an-initiative": "initiative/%s/i1" % CONTEXT, "on-nothing-held": "item/%s/b9" % CONTEXT}
RECORD = """---
id: record/%(context)s/2026-12-16-%(name)s
kind: analysis
about: %(about)s
date: 2026-12-16
---

# A record %(name)s
"""
ENTRY = "## observation/%(context)s/2026-12-16-%(name)s\n\nabout: %(about)s\n\nKept.\n\n"


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next(iter(GROUPS & set(found.tags)), None)


def given(step):
    """a record r1 (an observation o1), an initiative i1, r1 concerns i1, a record r2 that violates `v10c`: so the
    world built at the When says."""
    return None if group(step) else False


def build(step, which):
    """The fixture's specification copied in, and the records or the observations about the initiative and about b9."""
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    lay.records.mkdir(parents=True, exist_ok=True)
    if which == "g223":
        (lay.records / "observations.md").write_text("# Observations\n\n" + "".join(
            ENTRY % {"context": CONTEXT, "name": name, "about": about} for name, about in ABOUT.items()))
        return
    for name, about in ABOUT.items():
        (lay.records / ("2026-12-16-%s.md" % name)).write_text(RECORD % {"context": CONTEXT, "name": name,
                                                                        "about": about})


def runs(step):
    which = group(step)
    if which is None or step.term != "`spec check`":
        return False
    build(step, which)
    step.context["result"] = step.run("spec", "check")


def rows(out):
    """The rows `spec check` printed under v10c: its heading, then each row it names, indented."""
    found, inside = [], False
    for line in out.splitlines():
        if not line.startswith(" "):
            inside = line.removeprefix("warning ").split("  ")[0] == RULE
        elif inside:
            found.append(line.strip())
    return found


def then_not_returned(step):
    """`the specification service does not return the record r2` (the observation o2): no v10c row names the one
    about the initiative, while one names the one about b9, which the repository does not hold."""
    if group(step) is None or "result" not in step.context:
        return False
    done = step.context["result"]
    found = rows(done.stdout)
    assert "Traceback" not in done.stderr, done.stdout + done.stderr
    assert any("on-nothing-held" in row for row in found), done.stdout + done.stderr
    assert not any("on-an-initiative" in row for row in found), done.stdout + done.stderr


for _template in ("GivenK", "GivenDoes", "GivenCode", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenPrintsNot")(then_not_returned)
