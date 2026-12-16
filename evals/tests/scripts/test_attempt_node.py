"""scripts/attempt_node.py: the graph node of an attempt's task run alone for its batch by the arm's stand-in shop
program (evaluation_world), the batch finished where the node's reply is done, judged and counted from its run log."""
from evaluation_world import NODE, World

NODE_RUN = {"operation": NODE, "start": "2026-12-16T10:00:00+00:00", "duration": 4.0, "cost": 0.2,
            "tokens": {"input": 10, "output": 2, "cache read": 0, "cache creation": 0}, "permission denials": [],
            "session": "s1", "outcome": "done", "reason": None, "model": "opus", "effort": "max"}
ASKED = {"outcome": "refused", "reason": "open question", "content": {"question": "Which?"}}


def test_a_node_built_is_finished_and_its_check_passes(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"node runs": [NODE_RUN]})
    code, out, _ = world.run(monkeypatch, capsys)
    ends = world.kept()
    assert code == 0 and "outcome: done" in out and not world.requests("work", "batch", "run")
    assert {(e["end"], e["finish"], e["cost"]) for e in ends.values()} == {("passed", "accepted", 0.2)}
    assert {(e["acceptance"]["outcome"], tuple(e["models"]), tuple(e["efforts"])) for e in ends.values()} == \
        {("done", ("opus",), ("max",))}
    nodes = world.requests("work", "batch", "node")
    assert sorted(c["argv"][3:] for c in nodes) == [["--node", NODE, "--request", b] for b in ("batch-1", "batch-2")]
    assert sorted(c["argv"][3:] for c in world.requests("work", "batch", "done")) == [["batch-1", "t1"],
                                                                                    ["batch-2", "t1"]]


def test_a_finish_refused_is_kept_as_the_acceptance_naming_why(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"acceptance": "refused"})
    world.run(monkeypatch, capsys)
    assert {(e["finish"], tuple(e["acceptance"]["reasons"])) for e in world.kept().values()} == \
        {("refused", ("tests failed (test_x)",))}


def test_a_reply_neither_done_nor_a_question_is_broken_and_the_batch_is_not_finished(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"reply": {"outcome": "refused", "reason": "too hard", "content": {}}})
    world.run(monkeypatch, capsys)
    assert {(e["end"], e["reason"]) for e in world.kept().values()} == {("broken", "the node's reply ended refused: "
                                                                                   "too hard")}
    assert not world.requests("work", "batch", "done")


def test_a_question_where_one_is_due_is_given_to_the_check_and_the_batch_is_not_finished(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, due=True, unit="node")
    world.behave({"reply": ASKED})
    world.run(monkeypatch, capsys)
    assert {(e["end"], e["asked"], e["finish"]) for e in world.kept().values()} == {("passed", True, None)}
    assert not world.requests("work", "batch", "done")


def test_a_question_asked_where_none_is_due_fails_the_attempt(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"reply": ASKED})
    world.run(monkeypatch, capsys)
    assert {(e["end"], e["asked"]) for e in world.kept().values()} == {("failed", True)}


def test_a_node_whose_provider_failed_is_tried_once_more(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"provider failed": 1})
    world.run(monkeypatch, capsys)
    assert {e["end"] for e in world.kept().values()} == {"passed"}
    assert len(world.requests("work", "batch", "node")) == 4


def test_the_toolchain_the_shop_program_misses_refuses_the_evaluation_naming_it(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, unit="node")
    world.behave({"toolchain": "missing"})
    code, out, err = world.run(monkeypatch, capsys)
    assert code == 1 and "outcome: refused" in out
    assert "graph library missing (graph library:langgraph, version:1.3.0)" in err and not world.kept()
