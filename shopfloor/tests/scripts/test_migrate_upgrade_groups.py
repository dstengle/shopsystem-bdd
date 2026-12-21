"""migrate_upgrade_groups (i1542, upgrades r71-r77) on what the scenarios do not build: a group of several requirements,
the 0.30.0 step's comments, a capability and the items' blocks of it left in groups and named, an adapter spec's
capability, the sections beside Behaviour, and each result read back by the readers and unchanged by a second run."""
import backlog_items
import backlog_section
import pytest
import spec_grouped
import spec_read
from plumbing import layout
from upgrades import migrate_upgrade_groups as step

HEAD = "---\nid: capability/ex.org/shop/%s\nlanguage: codified-2\nretired: []\n---\n\n# C\n\n## Behaviour\n\n"
SEVERAL = """### [g1] A note is kept
Restates: r4@0.29.
graph: notes.add
serves: keep-notes
- [r1] When the person adds a note, the notes service
  shall keep the note.
Relied on by: lending#r3
- [r2] When the person adds a page, the notes service shall keep the page.
```given
the file `a.md` holds:
  ### [g9] not a heading

  - [r9] not a line
```

### [g2] A note is named
- [r3] When the person names a note, the notes service shall keep the note.

## Dropped

- r7@0.29: gone
"""
GIVEN = "```given\nthe file `a.md` holds:\n  ### [g9] not a heading\n\n  - [r9] not a line\n```\n"
SEVERAL_NEW = """### [r1] A note is kept
When the person adds a note, the notes service shall keep the note.
Relied on by: lending#r3
Restates: r4@0.29.
serves: keep-notes
graph: notes.add

%s
### [r2] A note is kept (2)
When the person adds a page, the notes service shall keep the page.
Restates: r4@0.29.
serves: keep-notes
graph: notes.add

%s
### [r3] A note is named
When the person names a note, the notes service shall keep the note.

## Dropped

- r7@0.29: gone
""" % (GIVEN, GIVEN)
ITEM = """---
id: item/ex.org/shop/i1
kind: item
status: shaped
provenance: own
---

# An item

## Requirements

### %s

serves: [g1 keep-notes, g8 keep-notes]

graph: [g5 notes.add]

#### [g5] A note is dated
- [r5] When the person dates a note, the notes service shall keep the note.
- [r6] When the person dates a page, the notes service shall keep the page.
"""


def _capability(root, name, behaviour, folder=""):
    path = layout.located(root / folder).capability(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEAD % name + behaviour)
    return path


def _item(root, capability):
    path = layout.located(root).backlog / "i1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ITEM % capability)
    return path


@pytest.fixture
def context(tmp_path, monkeypatch):
    monkeypatch.setattr(step, "folders", lambda root: [])
    return tmp_path


def _plan(root):
    """The step's changes, each file written."""
    changes = step.plan(root)
    for rel, text in changes.texts.items():
        (root / rel).write_text(text)
    return changes


def test_each_requirement_of_a_group_has_its_title_lines_and_given_block(context):
    path = _capability(context, "notes", SEVERAL)
    before = spec_read.capability(path)
    _plan(context)
    assert path.read_text() == HEAD % "notes" + SEVERAL_NEW
    after = spec_read.capability(path)
    assert after.problems == [] and after.dropped == before.dropped
    said = [(r.id, r.text, r.supports, g.restates, g.serves, g.graphs, g.given)
            for c in (before, after) for g in c.groups for r in g.requirements]
    assert said[:3] == said[3:]
    assert step.plan(context).texts == {} and step.plan(context).notes == []


def test_an_item_s_pairs_name_its_own_groups_requirements_then_the_capability_s(context):
    _capability(context, "notes", SEVERAL)
    path = _item(context, "notes")
    _plan(context)
    (block,) = backlog_section.read(backlog_items.parse(path.read_text(), "i1.md"), "i1.md")
    assert block.serves == (("r1", "keep-notes"), ("r2", "keep-notes"), ("g8", "keep-notes"))     # g8 no one has
    assert block.graphs == (("r5", "notes.add"), ("r6", "notes.add"))
    assert [(g.id, g.title, [r for r, _ in g.requirements]) for g in block.groups] == [
        ("r5", "A note is dated", ["r5"]), ("r6", "A note is dated (2)", ["r6"])]
    assert step.plan(context).texts == {}


def test_a_rewritten_capability_s_feature_is_left_to_features_generate(context):
    _capability(context, "notes", SEVERAL)
    feature = layout.located(context).feature("notes")
    feature.parent.mkdir(parents=True)
    held = "Feature: Notes\n\n  @g1 @r1 @r2\n  Scenario: A\n    Given a\n"
    feature.write_text(held)
    changes = step.plan(context)
    assert feature.relative_to(context).as_posix() not in changes.texts
    assert any("run shop features generate" in note for note in changes.notes), changes.notes


def test_a_comment_of_a_0_29_line_is_dropped(context):
    path = _capability(context, "notes", "### [g1] A\nRestates: r1@0.29.\n<!-- r1@0.29: **When** a,\n`b` shall c. -->\n"
                                         "- [r1] When a note is kept, the notes service shall keep the note.\n")
    _plan(context)
    assert path.read_text() == HEAD % "notes" + (
        "### [r1] A\nWhen a note is kept, the notes service shall keep the note.\nRestates: r1@0.29.\n")


@pytest.mark.parametrize("group, why", [
    ("### [g4] Bare\nRestates: r1@0.29.\n", "the group g4 has no requirement"),
    ("### [g4] Said\n- [r4] A line.\n\nA word of the person's.\n", "A word of the person's."),
    ("### [g4] Open\n- [r4] A line.\n```given\nthe file `a` holds:\n", "the given block of the group g4 is not closed")])
def test_a_capability_that_cannot_be_rewritten_is_left_whole_with_the_items_blocks_of_it(context, group, why):
    path = _capability(context, "notes", "### [g1] Kept\n- [r1] A line.\n\n" + group)
    item = _item(context, "notes")
    changes = step.plan(context)
    assert changes.texts == {} and changes.failures == []
    assert len(changes.notes) == 1 and path.relative_to(context).as_posix() in changes.notes[0], changes.notes
    assert why in changes.notes[0], changes.notes
    assert item.read_text() == ITEM % "notes"


def test_a_group_beside_a_requirement_of_none_is_written_in_its_form(context):
    path = _capability(context, "notes", "### [r1] Alone\nA line.\n\n### [g2] In a group\n- [r2] A line.\n")
    assert spec_grouped.found(context) == ["notes"]
    _plan(context)
    assert spec_grouped.found(context) == []
    assert spec_read.capability(path).problems == []
    assert [g.id for g in spec_read.capability(path).groups] == ["r1", "r2"]


def test_an_adapter_spec_s_capability_is_rewritten_and_names_no_item_s_group(tmp_path, monkeypatch):
    depot = "%s/" % (layout.default().adapters / "depot").as_posix()
    monkeypatch.setattr(step, "folders", lambda root: [depot])
    path = _capability(tmp_path, "stock", "### [g1] A\n- [r1] A line.\n", depot)
    item = _item(tmp_path, "stock")
    _plan(tmp_path)
    assert path.read_text() == HEAD % "stock" + "### [r1] A\nA line.\n"
    assert "serves: [g1 keep-notes, g8 keep-notes]" in item.read_text()
