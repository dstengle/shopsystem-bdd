"""backlog_graph (i1260): a requirement's `graph:` line laid below its line, after its `serves:` line, and the item's
`graph:` pairs read and written back byte-stable; a group id given for a requirement refused."""
import backlog_graph
import pytest
from backlog_section import Block, Group, render
from backlog_testing import state, work, write_item

TEXT = "## Behaviour\n\n### [r1] A thing\nA line.\n\n### [r2] Another\nA line.\nserves: a-job\n"


def test_the_lay_makes_the_graph_line_below_the_requirements_line():
    text = backlog_graph.lay(TEXT, [("r1", "queue.start")])
    assert "### [r1] A thing\nA line.\ngraph: queue.start\n\n### [r2]" in text


def test_the_lay_puts_the_graph_line_after_the_serves_line():
    text = backlog_graph.lay(TEXT, [("r2", "queue.start"), ("r2", "queue.stop"), ("r2", "queue.start")])
    assert "### [r2] Another\nA line.\nserves: a-job\ngraph: queue.start, queue.stop\n" in text


def test_the_pairs_are_rendered_on_the_block():
    block = Block("work-queue", [], [Group("r4", "A thing", [("r4", "A line.")])], graphs=(("r4", "queue.start"),))
    assert "\n\ngraph: [r4 queue.start]\n\n#### [r4] A thing" in render([block])


@pytest.mark.parametrize("option", [("--graph", "work-queue#g1", "queue.start"), ("--remove-graph", "work-queue#g1"),
                                    ("--serves", "work-queue#g1", "start-work")])
def test_a_group_id_is_no_requirement(ready_repo, option):
    """An id `<capability>#g<n>` is refused naming it, the item left as it was (i1779)."""
    write_item(ready_repo, "b1", status="shaped")
    before = state(ready_repo)
    done = work(ready_repo, "line", "b1", *option)
    assert done.returncode == 1 and "'work-queue#g1' is not a requirement <capability>#r<n>" in done.stderr, done.stderr
    assert state(ready_repo) == before
