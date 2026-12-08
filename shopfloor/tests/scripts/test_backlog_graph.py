"""backlog_graph (i1260): a group's `graph:` line laid under its heading, after its `serves:` line, and the item's
`graph:` pairs read and written back byte-stable."""
import backlog_graph
from backlog_section import Block, Group, render

TEXT = "## Behaviour\n\n### [g1] A thing\n- [r1] A line.\n\n### [g2] Another\nserves: a-job\n- [r2] A line.\n"


def test_the_lay_makes_the_graph_line_under_the_heading():
    text = backlog_graph.lay(TEXT, [("g1", "queue.start")])
    assert "### [g1] A thing\ngraph: queue.start\n- [r1] A line." in text


def test_the_lay_puts_the_graph_line_after_the_serves_line():
    text = backlog_graph.lay(TEXT, [("g2", "queue.start"), ("g2", "queue.stop"), ("g2", "queue.start")])
    assert "### [g2] Another\nserves: a-job\ngraph: queue.start, queue.stop\n- [r2] A line." in text


def test_the_pairs_are_rendered_on_the_block():
    block = Block("work-queue", [], [Group("g4", "A thing", [("r4", "A line.")])], graphs=(("g4", "queue.start"),))
    assert "\n\ngraph: [g4 queue.start]\n\n#### [g4] A thing" in render([block])
