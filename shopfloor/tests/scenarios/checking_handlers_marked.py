"""Handlers of checking's scenarios of a requirement marked as built (r266-r268, i1869), each a `work_queue_world.local`
that takes only a step of a scenario of one of them (`group`). The world is the domain-model fixture's spec
(tests/scripts/fixtures/domain-model/), written at the When: its notebook capability lists `notebook#r1` and
`notebook#r5` as unbuilt, and in r266 the requirement marked, `notebook#r2`, between them; in r268 the requirement id is
`notebook#r99`, which no requirement of the notebook has.

The Givens say only what the world is; the When runs `spec mark requirement`; the Thens read its exit, what it printed
and the notebook's file, which holds after a mark all it held but the id marked, and after a refusal all it held."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
MARKED = {"r266": "notebook#r2", "r267": "notebook#r2", "r268": "notebook#r99"}
UNBUILT = {"r266": "unbuilt: [r1, r2, r5]\n", "r267": "unbuilt: [r1, r5]\n", "r268": "unbuilt: [r1, r5]\n"}
LEFT = "unbuilt: [r1, r5]\n"


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in MARKED), None)


def given(step):
    """Each Given of the scenarios: the world the When writes says it."""
    if group(step) is None:
        return False


def notebook(step):
    return layout.located(step.repo).capability("notebook")


def runs(step):
    """`the session s1 marks the requirement id r2`: the fixture's spec written, then `spec mark requirement`."""
    if group(step) is None or step.term != "`spec mark requirement`":
        return False
    shutil.copytree(FIXTURE.spec, layout.located(step.repo).spec, dirs_exist_ok=True)
    text = notebook(step).read_text()
    assert text.count("unbuilt: []\n") == 1, text
    step.context["held"] = text.replace("unbuilt: []\n", UNBUILT[group(step)])
    notebook(step).write_text(step.context["held"])
    step.context["result"] = step.run("spec", "mark", "requirement", MARKED[group(step)])


def ran(step):
    return group(step) is not None and "result" in step.context


def then_does(step):
    """`the specification service sets the progress of the requirement r1 to `built``: the id marked, and it alone, is
    gone from the notebook's file; `the specification service names the requirement id r2`: what it printed holds it."""
    if not ran(step) or step.term not in ("set", "sets", "name", "names"):
        return False
    done = step.context["result"]
    if step.term in ("name", "names"):
        assert MARKED[group(step)] in done.stdout + done.stderr, (done.stdout, done.stderr)
        return None
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert notebook(step).read_text() == step.context["held"].replace(UNBUILT[group(step)], LEFT)


def then_refuses(step):
    """`the specification service refuses this request`: an error exit that is no usage error, nothing changed."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode != 0 and "usage:" not in done.stderr and "Traceback" not in done.stderr, (
        done.stdout, done.stderr)
    assert notebook(step).read_text() == step.context["held"]


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_refuses)
W.local("ThenDoes")(then_does)
