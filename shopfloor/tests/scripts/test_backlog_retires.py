"""`work line --retires` (b128): the new line and the old id under its block's `retired:`, the refusals, and the
retired line laid out of a spec."""
import backlog_items
import backlog_lines
import backlog_section
import spec_read
from backlog_section import Block, Group
from backlog_testing import git, work, write_item

LINE = ("While an initiative is `proposed`, when the person runs `work start` on the initiative, `work` shall set the status of the initiative to "
        "`started` and commit the initiative.")
CAP = "spec/capabilities/work-queue.md"


def item(repo, name="b1"):
    return backlog_items.find(repo, name)


def blocks(repo, name="b1"):
    return backlog_lines.read(item(repo, name), backlog_items.rel_of(repo, name))


def test_the_retired_line_reads_back_byte_stable():
    found = Block("work-queue", ["- **x** (noun): a thing."], [Group("g4", "T", [("r5", LINE)])], (), ("r1", "r3"))
    text = backlog_section.render([found])
    assert text.startswith("### work-queue\n\nretired: [r1, r3]\n\n- **x**")
    reader = backlog_section._Reader("t")
    for line in text.split("\n"):
        reader.line(line)
    assert reader.blocks == [found]


def test_a_retired_line_after_the_terms_is_refused():
    reader = backlog_section._Reader("t")
    reader.line("### work-queue")
    reader.line("- **x** (noun): a thing.")
    try:
        reader.line("retired: [r1]")
    except backlog_items.Refused as err:
        assert "retired:" in str(err)
    else:
        raise AssertionError("a retired: line after the terms was read")


def test_which_line_retires_which_id_reads_back_byte_stable_and_moves_with_its_line(ready_repo):
    """b323: the block's `retires:` pairs, after `retired:`, read back as written; renumbering moves the line's id
    of a pair, never the retired id; and an id `--no-line` retired is in no pair."""
    found = Block("work-queue", [], [Group("g4", "T", [("r5", LINE)])], (), ("r1", "r3"), retires=(("r5", "r1"),))
    text = backlog_section.render([found])
    assert text.startswith("### work-queue\n\nretired: [r1, r3]\nretires: [r5 r1]\n\n#### [g4]")
    reader = backlog_section._Reader("t")
    for line in text.split("\n"):
        reader.line(line)
    assert reader.blocks == [found]
    write_item(ready_repo, "b1", status="shaped")
    assert work(ready_repo, "line", "b1", "--retires", "work-queue#r1", LINE).returncode == 0
    assert work(ready_repo, "line", "b1", "--no-line", "--retires", "work-queue#r2").returncode == 0
    assert blocks(ready_repo)[0].retires == (("r5", "r1"),)
    moved = item(ready_repo)
    assert backlog_lines.renumber(ready_repo, moved, {"work-queue": {"g4", "r5"}})[-1] == ("work-queue#r5",
                                                                                       "work-queue#r6")
    assert backlog_lines.read(moved, "b1")[0].retires == (("r6", "r1"),)


def test_retires_writes_the_line_and_the_old_id_and_commits(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    done = work(ready_repo, "line", "b1", "--retires", "work-queue#r1", LINE)
    assert done.returncode == 0, done.stderr
    assert done.stdout == 'b1 "Fix the parser": work-queue#r5 %s\nb1 "Fix the parser": work-queue#r5 retires ' \
        'work-queue#r1\n' % LINE
    assert blocks(ready_repo) == [Block("work-queue", [], [Group("r5", "`work start` starts a proposed initiative", [("r5", LINE)],
                                                                 ("an initiative i1 that is `proposed`",))], (),
                                        ("r1",), retires=(("r5", "r1"),))]
    assert git(ready_repo, "show", "--name-only", "--format=", "HEAD").split() == [".shop/backlog/b1.md"]


def test_a_nonexistent_or_retired_id_is_refused_changing_nothing(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    head = git(ready_repo, "rev-parse", "HEAD")
    path = ready_repo / CAP
    path.write_text(path.read_text().replace("retired: []", "retired: [r9]"))
    git(ready_repo, "commit", "-qam", "a retired r9")
    head = git(ready_repo, "rev-parse", "HEAD")
    for ident in ("work-queue#r99", "work-queue#r9", "nothing#r1", "work-queue#g1"):
        done = work(ready_repo, "line", "b1", "--retires", ident, LINE)
        assert done.returncode == 1 and ident in done.stderr, (ident, done.stderr)
    assert git(ready_repo, "rev-parse", "HEAD") == head
    assert work(ready_repo, "line", "b1", "--retires", "work-queue#r1", LINE).returncode == 0
    done = work(ready_repo, "line", "b1", "--retires", "work-queue#r1", LINE)
    assert done.returncode == 1 and "retires work-queue#r1 already" in done.stderr, done.stderr


def test_retires_takes_only_a_line_into_its_own_capability(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    done = work(ready_repo, "line", "b1", "--retires", "work-queue#r1", "--into", "other", LINE)
    assert done.returncode == 1 and "goes into work-queue" in done.stderr, done.stderr
    done = work(ready_repo, "line", "b1", "--retires", "work-queue#r1", "--into", "work-queue", "--term",
                "- **x** (noun): a thing.")
    assert done.returncode == 1 and "--retires takes a requirement line" in done.stderr, done.stderr


def laid(repo, retired):
    write_item(repo, "b1", status="shaped")
    for ident in retired:
        assert work(repo, "line", "b1", "--retires", ident, LINE).returncode == 0
    backlog_lines.lay_onto(repo, item(repo))
    return (repo / CAP).read_text()


def test_a_line_laid_out_leaves_the_others(ready_repo):
    text = laid(ready_repo, ["work-queue#r1"])
    assert "### [r1] " not in text and "### [r2] " in text and "retired: [r1]" in text


def test_a_line_laid_out_takes_its_title_and_given_block(ready_repo):
    """r4's given block goes with it: the one left is that of the line which retires it."""
    text = laid(ready_repo, ["work-queue#r3", "work-queue#r4"])
    assert "### [r3]" not in text and "### [r4]" not in text and text.count("```given\nthe file") == 1
    assert "retired: [r3, r4]" in text


def test_laid_over_a_copy_the_spec_reads_clean(ready_repo, tmp_path):
    write_item(ready_repo, "b1", status="shaped")
    assert work(ready_repo, "line", "b1", "--retires", "work-queue#r3", LINE).returncode == 0
    backlog_lines.lay(ready_repo, item(ready_repo), tmp_path / "copy")
    cap = spec_read.capability(tmp_path / "copy" / CAP)
    assert cap.problems == [] and "r3" not in {g.id for g in cap.groups}
    assert "r3" in cap.retired and "r5" in {r.id for g in cap.groups for r in g.requirements}
