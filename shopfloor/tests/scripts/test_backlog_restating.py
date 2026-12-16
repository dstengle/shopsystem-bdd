"""A capability the 1.0.0 upgrade left with no `language:` and scaffold groups (i1665): recodified, the marker is
added to its frontmatter; an item's group of a scaffold group's id is laid into that group where it stands, and the
empty group's id is one an item's group may fill."""
import backlog_items
import backlog_lines
import backlog_recodify
import backlog_restating
import spec_read
from backlog_section import Group
from backlog_testing import git, work, write_item
from plumbing import layout

TEXT = """---
id: capability/ex/ctx/queue
title: Queue
retired: []
---

# Queue

## Behaviour

### [g1] r1@0.29
Restates: r1@0.29.
<!-- r1@0.29: The old line. -->

### [g2] Two
- [r5] When the person runs `work list`, `work` shall exit successfully.

## Dropped
"""
LINE = "When the person runs `work start`, `work` shall exit successfully."


def test_a_capability_with_no_language_is_given_the_marker_once_laid():
    laid = backlog_recodify.lay(TEXT)
    assert laid.startswith("---\nid: capability/ex/ctx/queue\ntitle: Queue\nretired: []\nlanguage: codified-2\n---\n")
    assert backlog_recodify.lay(laid) == laid


def test_a_group_of_a_scaffold_group_s_id_fills_it_in_place():
    text, left = backlog_restating.fill(TEXT, [Group("g1", "r1@0.29", [("r6", LINE)]), Group("g3", "New", [])])
    assert left == [Group("g3", "New", [])]
    assert "<!-- r1@0.29: The old line. -->\n- [r6] %s\n\n### [g2] Two" % LINE in text
    assert text.count("### [g1]") == 1


def test_a_group_that_has_a_requirement_is_not_filled():
    text, left = backlog_restating.fill(TEXT, [Group("g2", "Two", [("r6", LINE)])])
    assert text == TEXT and left == [Group("g2", "Two", [("r6", LINE)])]


def test_the_scaffold_group_is_one_an_item_s_group_may_fill(tmp_path):
    path = tmp_path / "queue.md"
    path.write_text(TEXT)
    cap = spec_read.capability(path, (*spec_read.MARKERS, ""))
    assert backlog_restating.filling(cap) == {"g1"}
    assert [g.restates for g in cap.groups if g.id == "g1"] == [[("queue", 1)]]


SCAFFOLD = "### [g5] r1@0.29\nRestates: r1@0.29.\n<!-- r1@0.29: The old line. -->\n\n"


def test_an_item_recodifies_a_capability_with_no_language_and_fills_its_scaffold_group(ready_repo):
    path = layout.located(ready_repo).capability("work-queue")
    path.write_text(path.read_text().replace("language: codified-2\n", "").replace("## Not yet", SCAFFOLD + "## Not yet"))
    git(ready_repo, "commit", "-qam", "work-queue as the 1.0.0 upgrade left it")
    write_item(ready_repo, "b1", status="shaped")
    for refused in (("--into", "work-queue", LINE), ("--retires", "work-queue#r1@0.29", LINE)):
        done = work(ready_repo, "line", "b1", *refused)
        assert done.returncode == 1 and "no codified capability work-queue" in done.stderr, done.stderr
    assert work(ready_repo, "line", "b1", "--recodify", "work-queue").returncode == 0
    done = work(ready_repo, "line", "b1", "--retires", "work-queue#r1@0.29", LINE)
    assert done.returncode == 0 and "work-queue#r5 %s" % LINE in done.stdout, done.stderr
    assert " retires " not in done.stdout, done.stdout
    held = backlog_items.find(ready_repo, "b1").sections["Requirements"]
    assert "#### [g5] r1@0.29\n- [r5] %s" % LINE in held and "retired:" not in held, held
    backlog_lines.lay_onto(ready_repo, backlog_items.find(ready_repo, "b1"))
    cap = spec_read.capability(path, ("codified-2",))
    assert [(g.id, [r.id for r in g.requirements]) for g in cap.groups][-1] == ("g5", ["r5"]), cap.groups
    assert path.read_text().count("### [g5]") == 1
