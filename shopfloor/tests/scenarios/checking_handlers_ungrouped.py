"""Handlers of checking's capability with a requirement no requirement group has (r232, r233, i1759), each a
`work_queue_world.local` that takes only a step of a scenario of its groups (`mine`). The world is the domain-model
fixture (tests/scripts/fixtures/domain-model/) written at the When: the capability c1 its notebook, whose every
requirement is rewritten under its own heading `### [r<n>] <title>`, the first with a `serves:` line, and its feature
generated again; where a Given has a requirement group have one, notebook's first group is left as it is beside them.
The When runs `spec check`; the Thens read its exit and its output."""
import re
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
GROUPS = {"r232", "r233"}
NAME = "notebook"
GROUP = re.compile(r"^### \[g\d+\] (.*)\n- \[(r\d+)\] ", re.MULTILINE)


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "checking" and bool(GROUPS & set(found.tags))


def given(step):
    """The instances and what the Givens say of them, the world written at the When."""
    if not mine(step):
        return False
    w = step.context.setdefault("ungrouped", {"mixed": False, "capability": None})
    if step.kind == "capability":
        w["capability"] = step.names[0]
    if step.kind == "requirement group":
        w["mixed"] = True


def ungroup(path, job):
    """The notebook at `path` with every requirement under its own heading, the first serving `job` by its own line."""
    text, count = GROUP.subn(r"### [\2] \1\n", path.read_text())
    assert count > 1 and "[g" not in text.split("## Behaviour")[1], text
    path.write_text(text.replace("\n\n### [r2]", "\nserves: %s\n\n### [r2]" % job, 1))


def build(step):
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    program = (FIXTURE.folder/ "notes_cli.py").read_text()
    (step.repo / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "scripts"',
                                                            repr(str(plugin_home.SCRIPTS))))
    path = lay.capability(NAME)
    ungroup(path, "keep-notes")
    generated = step.run("features", "generate")
    assert generated.returncode == 0, generated.stdout + generated.stderr
    if step.context.get("ungrouped", {}).get("mixed"):      # its first requirement in a group again
        first, rest = path.read_text().split("### [r1] ", 1)
        title, line = rest.split("\n", 1)
        path.write_text("%s### [g1] %s\n- [r1] %s" % (first, title, line))


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    build(step)
    step.context["result"] = step.run("spec", "check")


def ran(step):
    return mine(step) and "ungrouped" in step.context and "result" in step.context


def then_returns(step):
    """`returns `0 violations``: the count `spec check` ends with, and nothing unresolved nor a file problem."""
    if not ran(step):
        return False
    out = step.context["result"].stdout
    assert step.nps == ["`0 violations`"], step.nps
    assert re.search(r"^0 violations, \d+ warnings, 0 unresolved references, 0 file problems$", out, re.MULTILINE), out


def then_completes(step):
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr


def then_fails(step):
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode == 1 and done.gave("failed"), (done.outcome, done.stdout, done.stderr)


def then_names(step):
    """`names the capability c1`: the file problem that says it is of both forms."""
    if not ran(step) or step.term != "name":
        return False
    assert step.names == [step.context["ungrouped"]["capability"]], step.names
    said = "the capability %s has requirements in groups and requirements in no group" % NAME
    out = step.context["result"].stdout
    assert any(line.startswith("file: ") and said in line for line in out.splitlines()), out


W.local("GivenK")(given)
W.local("GivenDoes")(given)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(then_returns)
W.local("ThenExitsOk")(then_completes)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
