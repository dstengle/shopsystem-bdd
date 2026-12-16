"""scripts/attempt_graph.py: an attempt's batch run by the arm's stand-in shop program (evaluation_world), judged and
counted from its run log."""
import shutil
import tomllib
from pathlib import Path

from evaluation_world import World

NODE_RUN = {"operation": "implementers.build", "start": "2026-12-16T10:00:00+00:00", "duration": 4.0, "cost": 0.2,
            "tokens": {"input": 10, "output": 2, "cache read": 0, "cache creation": 0}, "permission denials": [],
            "session": "s1", "outcome": "done", "reason": None}


def test_a_batch_run_to_its_end_whose_check_passes_is_passed_and_told(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    world.behave({"node runs": [NODE_RUN]})
    code, out, _ = world.run(monkeypatch, capsys)
    ends = world.kept()
    assert code == 0 and "outcome: done" in out
    assert {e["end"] for e in ends.values()} == {"passed"} and {e["cost"] for e in ends.values()} == {0.2}
    assert sorted(e["batch"] for e in ends.values()) == ["batch-1", "batch-2"]
    assert "2 attempts planned: 2 judged" in (world.folder / "report.md").read_text()
    starts = world.requests("work", "batch", "start")
    assert len(starts) == 2 and len({c["cwd"] for c in starts}) == 2     # each attempt a checkout of its own


def test_the_arm_s_node_settings_are_the_sample_s_delivery_settings(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    world.run(monkeypatch, capsys, "--keep")
    held = {e["arm"]: tomllib.loads((Path(e["folder"]) / "notes" / ".shop" / "delivery.toml").read_text())
            for e in world.kept().values()}
    for e in world.kept().values():
        shutil.rmtree(e["folder"])
    assert held["variation"]["nodes"] == {"implementers.build": {"model": "sonnet"}}
    assert "nodes" not in held["baseline"]


def test_a_run_past_its_time_is_ended_broken_and_its_node_runs_still_count(tmp_path, monkeypatch, capsys):
    world = World(tmp_path, timeout=1)
    world.behave({"node runs": [NODE_RUN], "sleep": 30})
    code, _, _ = world.run(monkeypatch, capsys)
    ends = world.kept()
    assert code == 0 and {e["end"] for e in ends.values()} == {"broken"}
    assert {e["reason"] for e in ends.values()} == {"the time limit was reached"}
    assert {e["cost"] for e in ends.values()} == {0.2}


def test_a_run_that_ends_failed_with_no_question_is_broken_naming_why(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    world.behave({"outcome": "failed"})
    world.run(monkeypatch, capsys)
    assert {e["end"] for e in world.kept().values()} == {"broken"}
    assert {e["reason"] for e in world.kept().values()} == {"the run ended failed: a task failed (task:t1)"}


def test_a_question_asked_where_none_is_due_fails_the_attempt(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    asked = {"outcome": "refused", "reason": "open question", "content": {"question": "Which?"},
             "request": {"item": "i1"}}
    world.behave({"runs": [asked]})
    world.run(monkeypatch, capsys)
    assert {(e["end"], e["asked"]) for e in world.kept().values()} == {("failed", True)}


def test_a_question_asked_where_one_is_due_is_given_to_the_check_though_the_run_does_not_end_done(
        tmp_path, monkeypatch, capsys):
    world = World(tmp_path, due=True)
    asked = {"outcome": "refused", "reason": "open question", "content": {"question": "Which?"},
             "request": {"item": "i1"}}
    world.behave({"runs": [asked], "outcome": "refused"})
    world.run(monkeypatch, capsys)
    assert {(e["end"], e["asked"]) for e in world.kept().values()} == {("passed", True)}


def test_the_toolchain_the_shop_program_misses_refuses_the_evaluation_naming_it(tmp_path, monkeypatch, capsys):
    world = World(tmp_path)
    world.behave({"toolchain": "missing"})
    code, out, err = world.run(monkeypatch, capsys)
    assert code == 1 and "outcome: refused" in out
    assert "graph library missing (graph library:langgraph, version:1.3.0)" in err and not world.kept()
