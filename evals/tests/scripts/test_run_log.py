"""scripts/run_log.py: an attempt's figures read from the node runs of its batch's run log."""
import json

import run_log

AGENT = {"operation": "implementers.build", "start": "2026-12-16T10:00:00+00:00", "duration": 10.0, "cost": 0.3,
         "tokens": {"input": 100, "output": 20, "cache read": 5, "cache creation": 1}, "permission denials": [{}],
         "session": "s1"}
SCRIPT = {"operation": "batches.finish", "start": "2026-12-16T10:00:20+00:00", "duration": 2.5, "cost": None,
          "tokens": None, "permission denials": None, "session": None}


def test_an_attempt_s_figures_are_the_sums_of_its_node_runs():
    review = {**AGENT, "operation": "reviews.review", "session": "s2", "start": "2026-12-16T10:00:10+00:00"}
    found = run_log.figures([AGENT, review, SCRIPT], 1.5)
    assert found["cost"] == 0.6 and found["output_tokens"] == 40 and found["new_input_tokens"] == 202
    assert found["cache_read_tokens"] == 10
    assert found["seconds"] == 22.5     # from the first start to the end of the last
    assert [a["session"] for a in found["agents"]] == ["s1", "s2"]
    assert set(found) == {"cost", "output_tokens", "new_input_tokens", "cache_read_tokens", "seconds", "agents",
                          "models", "efforts"}


def test_an_attempt_keeps_the_agent_models_and_efforts_its_node_runs_ran_on_each_once():
    review = {**AGENT, "operation": "reviews.review", "model": "opus", "effort": "high"}
    found = run_log.figures([{**AGENT, "model": "sonnet"}, review, {**review, "session": "s3"}, SCRIPT], 1.5)
    assert found["models"] == ["sonnet", "opus"] and found["efforts"] == ["high"]
    assert [(a["model"], a["effort"]) for a in found["agents"]] == [("sonnet", None), ("opus", "high"), ("opus", "high")]


def test_a_killed_agent_is_counted_at_its_budget_and_its_tokens_are_unknown():
    killed = {**AGENT, "cost": None, "tokens": None, "outcome": "broken", "reason": "timed out"}
    found = run_log.figures([killed, SCRIPT], 1.5)
    assert found["cost"] == 1.5 and found["output_tokens"] is None


def test_an_agent_that_ended_telling_no_cost_is_not_counted_at_its_budget():
    found = run_log.figures([{**AGENT, "cost": None, "outcome": "done"}, SCRIPT], 1.5)
    assert found["cost"] == 0


def test_a_run_with_no_node_run_spent_nothing():
    assert run_log.figures([], 1.5)["cost"] == 0 and run_log.figures([], 1.5)["seconds"] == 0


def test_the_log_is_found_beside_the_graph_run_else_in_the_batch_s_driver_folder(tmp_path):
    driver = tmp_path / "notes" / ".shop" / "worktrees" / "batch-3-driver"
    driver.mkdir(parents=True)
    (driver / run_log.LOG).write_text(json.dumps(AGENT) + "\nno entry\n" + json.dumps(SCRIPT) + "\n")
    said = {"outcome": "done", "content": {"graph run": str(driver / "graph-run-1.json")}}
    assert run_log.located(said, tmp_path / "notes", "batch-3") == driver / run_log.LOG
    assert run_log.located(None, tmp_path / "notes", "batch-3") == driver / run_log.LOG
    assert run_log.located(None, tmp_path / "notes", "batch-4") is None
    assert run_log.read(driver / run_log.LOG) == [AGENT, SCRIPT] and run_log.read(None) == []
