"""Handlers of checking's scenarios of a file that is not of its file form (r177-r179, b930), each a
`work_queue_world.local` that takes only a step of their groups (`mine`). The world is the domain-model fixture
(tests/scripts/fixtures/domain-model/), which `spec check` passes, with one file of it changed at the When, the file f1:

- g177: a vocabulary file whose `kind:` is the model file's (`spec/vocabulary/notes.md`), not conforming to the kind
  form;
- g178: a model file whose id is of the type `model` (`spec/modules/notes.md`), not conforming to the id type form;
- g179: a design-decision with no `status:` (`spec/decisions/0001-notes.md`), not conforming to the frontmatter form.

The When runs `spec check`; the Thens read its exit and its output: the one finding it has is a file problem of the
file f1. The world as it is before the change passes (`runs` checks it)."""
import shutil
import sys
from pathlib import Path

from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "tests" / "scripts" / "fixtures" / "domain-model"
VOCABULARY, MODULE = "spec/vocabulary/notes.md", "spec/modules/notes.md"
DECISION = "spec/decisions/0001-notes.md"
DECIDED = """---
id: design-decision/example.org/fixture/domain-model/notes
kind: design-decision
summary: A note is kept in a file.
status: accepted
tier: judgement
---

# Notes

## Decision

A note is kept in a file.
"""
# of each group, the file f1, the frontmatter line of it that is changed and what takes its place
WORLDS = {"g177": (VOCABULARY, "kind: vocabulary\n", "kind: module\n"),
          "g178": (MODULE, "id: module/", "id: model/"),
          "g179": (DECISION, "status: accepted\n", "")}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((g for g in WORLDS if g in found.tags), None)


def mine(step):
    return group(step) is not None


def given(step):
    """a file f1; the file f1 does not conform to the form: the world the When writes."""
    return None if mine(step) else False


def build(repo):
    for part in ("spec", "features"):
        shutil.copytree(FIXTURE / part, repo / part, dirs_exist_ok=True)
    program = (FIXTURE / "notes_cli.py").read_text()
    (repo / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "plugin" / "scripts"',
                                                       repr(str(plugin_home.SCRIPTS))))
    (repo / DECISION).parent.mkdir(parents=True, exist_ok=True)
    (repo / DECISION).write_text(DECIDED)


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    build(step.repo)
    before = step.run("spec", "check")
    assert before.returncode == 0, before.stdout + before.stderr
    rel, said, written = WORLDS[group(step)]
    text = (step.repo / rel).read_text()
    assert text.count(said) == 1, text
    (step.repo / rel).write_text(text.replace(said, written))
    step.context["form_check"] = step.run("spec", "check")


def then_fails(step):
    """the specification service fails this check: `spec check` exits 1."""
    if not mine(step) or "form_check" not in step.context:
        return False
    done = step.context["form_check"]
    assert done.returncode == 1, done.stdout + done.stderr


def then_names(step):
    """the specification service names the file f1: the one file problem of `spec check` is of it."""
    if not mine(step) or "form_check" not in step.context or step.term != "name":
        return False
    done = step.context["form_check"]
    found = [line for line in done.stdout.splitlines() if line.startswith("file: ")]
    assert len(found) == 1 and found[0].startswith("file: %s: " % WORLDS[group(step)][0]), done.stdout + done.stderr


for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
