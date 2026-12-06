"""Handlers of checking's scenario of a frame whose slot names a term whose word begins with a preposition (r191,
b111), a `work_queue_world.local` that takes only a step of its group (`mine`). The world is the domain-model fixture
(tests/scripts/fixtures/domain-model/), written at the When, with the kind `after action review` (term t2, its word
w1 beginning with the preposition p1 `after`) and the relation verb `get` (term t1) whose frame f1
`<note> gets <after action review>.` has the slot s1 naming it; `spec check` run, which passes: the slot reads as the
kind, not as the preposition `after` and an object `action review`.

The Givens are the world the When writes; the Then reads the run's exit and output."""
import shutil
import sys
from pathlib import Path

import spec_modules
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model"
GROUP = "g191"
KIND = "after action review"
# (the file of a layout, text it holds, text it is given in its place)
EDITS = (
    (lambda lay: lay.vocabulary / "notes.md", "- **add** (verb",
     "- **%s** (noun) → object %s. A look back at the work on a note.\n"
     "- **get** (verb, state) → relation note.gets. Forms: gets, got. Frame: <note> gets <%s>.\n"
     "- **add** (verb" % (KIND, KIND, KIND)),
    (lambda lay: lay.spec / spec_modules.NAME / "notes.md", "relations: carries → tag (many)",
     "relations: carries → tag (many); gets → %s (many)" % KIND),
    (lambda lay: lay.spec / spec_modules.NAME / "notes.md", "object tag\n",
     "object %s\n  attributes: text (text)\n\nobject tag\n" % KIND),
)


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and Path(found.feature.filename).stem == "checking" and GROUP in found.tags)


def given(step):
    """a frame f1, terms t1 and t2, a word w1, a preposition p1, a slot s1; the term t1 has the frame f1, the term t2
    has the word w1, the word w1 begins with the preposition p1, the slot s1 refers to the term t2, the frame f1 has
    the slot s1: the world the When writes."""
    return None if mine(step) else False


def build(step):
    lay = layout.located(step.repo)
    fixture = layout.located(FIXTURE)
    shutil.copytree(fixture.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(fixture.features, lay.features, dirs_exist_ok=True)
    program = (FIXTURE / "notes_cli.py").read_text()
    (lay.folder / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "scripts"',
                                                             repr(str(plugin_home.SCRIPTS))))
    for where, old, new in EDITS:
        path = where(lay)
        text = path.read_text()
        assert old in text, text
        path.write_text(text.replace(old, new, 1))


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    build(step)
    step.context["preposition_check"] = step.run("spec", "check")


def then_passes(step):
    """the specification service completes this request: `spec check` passes, no v_t13 row naming the frame."""
    if not mine(step) or "preposition_check" not in step.context:
        return False
    done = step.context["preposition_check"]
    assert done.returncode == 0 and done.gave("passed") and "v_t13" not in done.stdout, done.stdout + done.stderr


for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_passes)
