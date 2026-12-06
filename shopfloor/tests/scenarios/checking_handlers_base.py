"""Handlers of checking's scenarios of a domain model element that names a kind of the base grammar (r189, r190, b206),
each a `work_queue_world.local` that takes only a step of its groups (`mine`). The world is the domain-model fixture
(tests/scripts/fixtures/domain-model/), written at the When, the base grammar's term t1 its kind `agent`:

- g189: the element e1 the relation `refers to → agent` of the note;
- g190: the element e2 notes' `object agent`, with no vocabulary entry meaning it, and the element e1 under it its
  attribute `badge`, whose entry means `attribute agent.badge`, and notebook's line r10 saying "the badge of the
  person", which reads only once the agent is the base grammar's kind (the person is an actor kind of agent).

The contract annotated and the features generated, `spec check` is run; the Then reads its exit."""
import shutil
import sys
from pathlib import Path

import spec_modules
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
GROUPS = {"g189", "g190"}
KIND = "agent"
RELATION = "  relations: carries → tag (many)\n"
OBJECT = "object %s\n  attributes: badge (text)\n\n" % KIND
GROUP = ("\n\n### [g10] A note filed while the person is badged is archived\n- [r10] While the badge of the person is "
         "`x`, when the person files a note, the notes service shall archive the note.\n")
ENTRY = "- **badge** (attribute) → attribute %s.badge. What an agent is known by.\n" % KIND


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next(iter(GROUPS & set(found.tags)), None)


def given(step):
    """a term t1, an element e1 (e2); this base grammar has the term t1, the element e1 refers to the term t1, the
    term t1 spells the element e2, the element e1 belongs to the element e2, no term means the element e2: so the world
    built at the When says; the element under the object is e1 and the object e2, as that world declares."""
    which = group(step)
    if which == "g190" and " belongs to " in step.text:
        assert step.names == ["e1", "e2"], step.text
    return None if which else False


def build(step, which):
    """The fixture copied into the repository with the relation to the base kind (g189), or the object the base kind
    spells with its attribute, the attribute's entry alone and notebook's r10 (g190)."""
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    shutil.copytree(FIXTURE.features, lay.features, dirs_exist_ok=True)
    program = (FIXTURE.folder / "notes_cli.py").read_text()
    (lay.folder / "notes_cli.py").write_text(program.replace('Path(__file__).resolve().parents[4] / "scripts"',
                                                            repr(str(plugin_home.SCRIPTS))))
    model = next(p for p in spec_modules.files(lay.folder) if p.stem == "notes")
    text = model.read_text()
    if which == "g189":
        assert RELATION in text, text
        model.write_text(text.replace(RELATION, RELATION.rstrip("\n") + "; refers to → %s (many)\n" % KIND, 1))
        return
    at = text.rindex("```")
    model.write_text(text[:at] + OBJECT + text[at:])
    vocabulary = lay.vocabulary / "notes.md"
    vocabulary.write_text(vocabulary.read_text().rstrip("\n") + "\n" + ENTRY)
    notebook = lay.capabilities / "notebook.md"
    notebook.write_text(notebook.read_text().rstrip("\n") + GROUP)
    step.run("spec", "annotate")
    step.run("features", "generate")


def runs(step):
    which = group(step)
    if which is None or step.term != "`spec check`":
        return False
    build(step, which)
    step.context["result"] = step.run("spec", "check")


def then_ok(step):
    """the specification service completes this request: `spec check` exits 0."""
    if group(step) is None or "result" not in step.context:
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stdout + done.stderr


for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsOk")(then_ok)
