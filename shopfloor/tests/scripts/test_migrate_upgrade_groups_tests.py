"""migrate_upgrade_groups_tests (i1771, upgrades r82, r83, r85, r86) on what the scenarios do not build: a module that
binds a feature by naming it, a name that only ends in the feature's, a group of several requirements, alone and beside
one of one, a group id no capability has beside one it maps, a capability left in groups, and a second run that changes
nothing."""
import pytest
from plumbing import layout
from upgrades import migrate_upgrade_groups as step

HEAD = "---\nid: capability/ex.org/shop/%s\nlanguage: codified-2\nretired: []\n---\n\n# C\n\n## Behaviour\n\n"
ONE = "### [g1] A note is kept\n- [r4] When the person adds a note, the notes service shall keep the note.\n"
SEVERAL = ONE + "- [r5] When the person adds a page, the notes service shall keep the page.\n"
LEFT = "### [g1] Kept\n- [r4] A line.\n\n### [g2] Bare\nRestates: r1@0.29.\n"
MODULE = 'FEATURE = "features/%s.feature"\nWORLDS = {"%s": 1}\nTAG = "@%s"\n'


@pytest.fixture
def context(tmp_path, monkeypatch):
    monkeypatch.setattr(step, "folders", lambda root: [])
    return tmp_path


def _capability(root, behaviour):
    path = layout.located(root).capability("notes")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEAD % "notes" + behaviour)


def _module(root, name, text):
    path = layout.located(root).scenarios / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def _plan(root):
    changes = step.plan(root)
    for rel, text in changes.texts.items():
        (root / rel).write_text(text)
    return changes


def test_a_module_that_names_the_feature_has_each_group_id_as_its_requirement_s(context):
    _capability(context, ONE)
    path = _module(context, "world_notes.py", MODULE % ("notes", "g1", "g1"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("notes", "r4", "r4"), changes.notes
    assert not any("world_notes.py" in note for note in changes.notes), changes.notes
    assert _plan(context).texts == {}


def test_a_module_of_another_feature_whose_name_ends_in_it_is_named_and_left(context):
    _capability(context, ONE)
    path = _module(context, "world_other.py", MODULE % ("work-notes", "g1", "g1"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("work-notes", "g1", "g1")
    (note,) = [note for note in changes.notes if "world_other.py" in note]
    assert "g1 (no group of a capability it binds has it)" in note, note


def test_a_group_of_several_requirements_is_named_and_its_module_left(context):
    _capability(context, SEVERAL)
    path = _module(context, "notes_handlers.py", MODULE % ("notes", "g1", "g1"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("notes", "g1", "g1")
    (note,) = [note for note in changes.notes if "notes_handlers.py" in note]
    assert "g1 (its group has no one requirement)" in note, note


def test_beside_a_group_of_several_requirements_a_group_of_one_is_written_as_its_requirement(context):
    _capability(context, SEVERAL + "\n### [g2] A page is shown\n- [r6] When the person shows a page, the notes "
                "service shall show the page.\n")
    path = _module(context, "notes_handlers.py", MODULE % ("notes", "g1", "g2"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("notes", "g1", "r6"), changes.notes
    (note,) = [note for note in changes.notes if "notes_handlers.py" in note]
    assert "keeps the group id g1 (its group has no one requirement)" in note and "g2" not in note, note


def test_a_group_id_no_capability_it_binds_has_leaves_its_module_whole(context):
    _capability(context, ONE)
    path = _module(context, "notes_handlers.py", MODULE % ("notes", "g1", "g9"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("notes", "g1", "g9")
    (note,) = [note for note in changes.notes if "notes_handlers.py" in note]
    assert "is left as it is" in note and "g9 (no group of a capability it binds has it)" in note, note


def test_a_group_id_of_a_capability_left_in_groups_is_kept_and_not_named(context):
    _capability(context, LEFT)
    path = _module(context, "notes_handlers.py", MODULE % ("notes", "g1", "g2"))
    changes = _plan(context)
    assert path.read_text() == MODULE % ("notes", "g1", "g2")
    assert not any("notes_handlers.py" in note for note in changes.notes), changes.notes
