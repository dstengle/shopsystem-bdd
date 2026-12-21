"""A requirement with its own title, in no group, on an item (i1760): read and written back byte-stable, laid into its
capability with its job and its given block, renumbered with its one id, and what a line that retires one keeps."""
import re

import backlog_items
import backlog_lines
import backlog_section
import context_ports
import conversation_requests
import model_retired
import pytest
import spec_composition
import spec_read
from backlog_section import Block, Group
from backlog_testing import git, work, write_item
from plumbing import layout

CAP, JOB = "work-queue", "start-work"
LINE = ("While an initiative is `started`, when the person runs `work abandon` on the initiative, `work` shall set the "
        "status of the initiative to `abandoned`.")
OTHER = LINE.replace("abandon`", "pause`")
DATA = ("the file `notes.md` holds:", "  The first line.", "  The second line.")
LIVE = "### [r1] Started\nWhen the person runs `work start` on an initiative,\n`work` shall start it.\nserves: %s\n\n" \
       "```given\n%s\n```\n\n### [r2] Stopped\n%s\n\n" % (JOB, "\n".join(DATA), OTHER)


@pytest.fixture
def repo(ready_repo):
    """The fixture's repository, its work-queue written with no groups, and a shaped item b1."""
    path = layout.located(ready_repo).capability(CAP)
    path.write_text(re.sub(r"(?ms)^## Behaviour\n.*?(?=^## )", lambda _: "## Behaviour\n\n" + LIVE, path.read_text()))
    git(ready_repo, "commit", "-qam", "no groups")
    write_item(ready_repo, "b1", status="shaped")
    return ready_repo


def item(repo):
    return backlog_items.find(repo, "b1")


def block(repo):
    return backlog_lines.read(item(repo), "b1")[0]


def line(repo, *args):
    done = work(repo, "line", "b1", *args)
    assert done.returncode == 0, done.stderr
    return done.stdout


def laid(repo):
    """work-queue's file with the item laid over it, and as spec_read reads it."""
    backlog_lines.lay_onto(repo, item(repo))
    path = layout.located(repo).capability(CAP)
    cap = spec_read.capability(path)
    assert cap.problems == []
    return path.read_text(), {g.id: g for g in cap.groups}, cap


def test_it_reads_back_byte_stable():
    found = Block(CAP, [], [Group("r3", "One", [("r3", LINE)], DATA), Group("r4", "- [r9] odd", [("r4", "- [r9] x")])],
                  serves=(("r3", JOB),), graphs=(("r4", "work.start"),))
    reader = backlog_section._Reader("t")
    for row in backlog_section.render([found]).split("\n"):
        reader.line(row)
    assert reader.blocks == [found]


@pytest.mark.parametrize("second", ["- [r4] Another.", "Another."])
def test_a_second_line_under_its_heading_is_refused(second):
    reader = backlog_section._Reader("t")
    for row in ("### work-queue", "#### [r3] One", LINE):
        reader.line(row)
    with pytest.raises(backlog_items.Refused):
        reader.line(second)


def test_it_is_laid_with_its_job_under_its_line(repo):
    line(repo, "--into", CAP, "--group", "Abandoned", LINE, "--serves", JOB)
    line(repo, "--into", CAP, "--given", CAP + "#r3", "\n".join(DATA))
    line(repo, "--serves", CAP + "#r2", JOB)
    text, groups, _ = laid(repo)
    assert "### [r3] Abandoned\n%s\nserves: %s\n\n```given\n%s\n```\n" % (LINE, JOB, "\n".join(DATA)) in text
    assert "### [r2] Stopped\n%s\nserves: %s\n" % (OTHER, JOB) in text
    assert [r.text for r in groups["r3"].requirements] == [LINE]


def test_a_job_it_serves_already_is_refused(repo):
    done = work(repo, "line", "b1", "--serves", CAP + "#r1", JOB)
    assert done.returncode == 1 and "%s#r1 serves the job %s already" % (CAP, JOB) in done.stderr, done.stderr
    line(repo, "--retires", CAP + "#r1", LINE)      # the item's own, which keeps the job
    done = work(repo, "line", "b1", "--serves", CAP + "#r3", JOB)
    assert done.returncode == 1 and "%s#r3 to the job %s already" % (CAP, JOB) in done.stderr, done.stderr


def test_the_one_that_retires_it_keeps_its_title_its_job_and_its_given_block(repo):
    line(repo, "--retires", CAP + "#r1", LINE)
    assert block(repo) == Block(CAP, [], [Group("r3", "Started", [("r3", LINE)], DATA)], (), ("r1",),
                                retires=(("r3", "r1"),), serves=(("r3", JOB),))
    text, groups, cap = laid(repo)
    assert list(groups) == ["r2", "r3"] and cap.retired == ["r1"], text


def test_a_title_given_to_the_one_that_retires_it_is_its_title(repo):
    line(repo, "--retires", CAP + "#r1", "--group", "Begun", LINE)
    assert block(repo).groups[0].title == "Begun"


def test_lines_with_no_title_given_take_the_item_s_numbered(repo):
    line(repo, "--into", CAP, LINE)
    line(repo, "--into", CAP, OTHER)
    assert [(g.id, g.title) for g in block(repo).groups] == [("r3", "Fix the parser"), ("r4", "Fix the parser (2)")]


def test_no_line_joins_it(repo):
    line(repo, "--into", CAP, LINE)
    done = work(repo, "line", "b1", "--into", CAP, "--in", "r3", OTHER)
    assert done.returncode == 1 and "has no group r3" in done.stderr, done.stderr


def test_its_one_id_is_renumbered_with_its_pairs(repo):
    line(repo, "--retires", CAP + "#r1", LINE)
    moved = item(repo)
    assert backlog_lines.renumber(repo, moved, {CAP: {"r3"}}) == [(CAP + "#r3", CAP + "#r4")]
    found = backlog_lines.read(moved, "b1")[0]
    assert (found.groups[0].id, found.groups[0].requirements) == ("r4", [("r4", LINE)])
    assert (found.serves, found.retires) == ((("r4", JOB),), (("r4", "r1"),))


def test_what_reads_a_file_by_its_lines_finds_it(repo):
    path = layout.located(repo).capability(CAP)
    path.write_text(path.read_text().replace("\nlanguage:", "\nmodule: queues\nlanguage:", 1))
    assert model_retired.live(path) == [CAP + "#r1", CAP + "#r2"]
    assert CAP in [name for name, _ in spec_composition.held(repo)]
    assert conversation_requests.requirement_title(repo, CAP, "r2") == "Stopped"
    line(repo, "--into", CAP, LINE)
    assert context_ports.ids(item(repo)) == [CAP + "#r3"]


def test_removed_it_takes_the_job_it_serves_with_it(repo):
    line(repo, "--into", CAP, LINE, "--serves", JOB)
    line(repo, "--into", CAP, OTHER)
    line(repo, "--remove", CAP + "#r3")
    assert block(repo).serves == () and [g.id for g in block(repo).groups] == ["r4"]
