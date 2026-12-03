"""Handlers of the scenarios of a specification with an old modules folder (checking r183, parsing r32, b927), each a
`work_queue_world.local` that takes only a step of their groups (`mine`). The world is the domain-model fixture
(tests/scripts/fixtures/domain-model/), which `spec check` passes and whose requirement r1 is in the language, with its
modules folder moved to `spec/model/` at the When: the old modules folder o1, which holds the model file m1
`spec/model/notes.md`.

The When runs `spec check`, or `spec parse` of r1, on the world before the move too (`runs` checks it passes). The Thens
read the outcome and what was said: of the check the one finding, a file problem, of the parse the refusal, each naming
the folder and the upgrade."""
import shutil
import sys
from pathlib import Path

from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests" / "scripts" / "fixtures" / "domain-model"
LINE = "When the person adds a note, the notes service shall file the note."
GROUPS = {("checking", "g183"): ("`spec check`", ["check"]),
          ("parsing", "g32"): ("`spec parse`", ["parse", LINE])}
REFUSE = ("refuse", "refuses")
OLD, UPGRADE = "spec/model/", "run shop migrate upgrade"
OUTCOMES = {"`spec check`": "failed", "`spec parse`": "refused"}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None:
        return None
    stem = Path(found.feature.filename).stem
    return next((GROUPS[key] for key in GROUPS if key[0] == stem and key[1] in found.tags), None)


def given(step):
    """a model file m1, an old modules folder o1, a requirement r1; what holds what: the world the When writes."""
    return None if group(step) else False


def build(repo):
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, repo / part, dirs_exist_ok=True)
    program = (FIXTURE / "notes_cli.py").read_text()
    (repo / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "plugin" / "scripts"',
                                                       repr(str(plugin_home.SCRIPTS))))


def runs(step):
    mine = group(step)
    if not mine or step.term != mine[0]:
        return False
    build(step.repo)
    before = step.run("spec", *mine[1])
    assert before.returncode == 0, before.stdout + before.stderr
    (step.repo / "spec/modules").rename(step.repo / OLD)
    assert (step.repo / OLD / "notes.md").is_file()
    step.context["old_folder"] = step.run("spec", *mine[1])


def then_ends(step):
    """the service fails this check, or refuses this request."""
    mine = group(step)
    if not mine or "old_folder" not in step.context:
        return False
    done = step.context["old_folder"]
    assert done.gave(OUTCOMES[mine[0]]), done.stdout + done.stderr


def then_does(step):
    """the language service refuses this request; the service names the old modules folder o1, in the check's one
    finding or in the parse's refusal."""
    mine = group(step)
    if not mine or "old_folder" not in step.context or step.term not in REFUSE + ("name",):
        return False
    if step.term in REFUSE:
        return then_ends(step)
    done = step.context["old_folder"]
    said = done.stdout.splitlines() if mine[0] == "`spec check`" else done.stderr.splitlines()
    if mine[0] == "`spec check`":
        assert len(said) == 2 and said[0].startswith("file: ") and said[1].endswith(" 1 file problems"), said
    assert OLD in said[0] and UPGRADE in said[0], done.stdout + done.stderr


for _template in ("GivenK", "GivenDoes", "GivenK_A"):
    W.local(_template)(given)
for _kind in ("model file", "old modules folder", "requirement"):
    W.local("GivenK", _kind)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenDoes")(then_does)
