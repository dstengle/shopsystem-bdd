"""batch_route and batch_route_build (decision 0193, batches r318, r338): each routing decision is registered with a
transition line of batches.run; a node run's outcome and reason pick the decisions whose transitions hold them; a
reply's reasons and names are read from an envelope, an implementer's reply or plain text; a request lacking a thing
of its operation is the routing's fault; and the decisions' requests over a batch the queries read."""
import json
import re

import batch_queries
import batch_route
import batch_route_build
import batch_route_settle
import pytest
from batch_plan import Batch, Task
from plumbing import layout, plugin_home


def batch(status, *statuses):
    tasks = [Task("t%d" % k, "b%d" % k, s, "batch-1-b%d" % k) for k, s in enumerate(statuses, 1)]
    return Batch("batch-1", "batch/x/batch-1", status, "main", "abc", "batch-1", None, tasks)


def test_every_decision_is_a_line_of_batches_run():
    # a line of the graph is of any capability (reviews' too, b1196), so each is known by its whole id
    # a group's `graph:` line names its requirements, a requirement's own heading once the groups are upgraded (i1776)
    graphed = {"%s#%s" % (path.stem, ident)
               for path in layout.of(plugin_home.HOME).capabilities.glob("*.md")
               for section in re.split(r"(?m)^### ", path.read_text(encoding="utf-8"))
               if re.search(r"(?m)^graph: batches\.run$", section)
               for ident in re.findall(r"(?m)^(?:- )?\[(r\d+)\]", section)}
    lines = [d.line for d in batch_route_build.DECISIONS]
    assert len(lines) == len(set(lines))
    assert set(lines) <= graphed


def test_decisions_taken_by_node_outcome_and_reason():
    assert [d.line for d in batch_route.taken("implementers.build", "refused", ["open question"])] == [
        "batches#r548", "batches#r550"]
    assert batch_route.taken("implementers.build", "refused", ["something else"]) == []
    assert [d.line for d in batch_route.taken("batches.finish", "refused", [])] == ["batches#r290"]
    assert [d.line for d in batch_route.taken("batches.finish", "refused", ["chore breaking"])] == [
        "batches#r362", "batches#r290"]
    assert [d.line for d in batch_route.taken("batches.finish", "refused", ["bad usage"])] == ["batches#r290"]
    assert batch_route.taken("batches.resume", "refused", []) == []


def test_a_reply_read(tmp_path):
    envelope = tmp_path / "envelope.json"
    envelope.write_text(json.dumps({"outcome": "refused", "errors": [{"reason": "chore breaking",
                                                                       "names": ["file:src/a.py"]}]}))
    assert batch_route.reply(str(envelope))[:2] == (["chore breaking"], ["file:src/a.py"])
    asked = tmp_path / "reply.json"
    asked.write_text(json.dumps({"report": "", "question": "Which one?"}))
    assert batch_route.reply(str(asked))[:2] == (["open question"], ["question:Which one?"])
    plain = tmp_path / "reply.txt"
    plain.write_text("Which one?\n")
    assert batch_route.reply(str(plain)) == ([], [], "Which one?\n")
    assert batch_route.reply(None) == ([], [], "")


def test_a_request_lacking_a_thing_is_broken():
    operations = {"batches.finish": ["task", "batch"]}
    assert batch_route.checked([{"operation": "batches.finish", "task": "t1", "batch": "batch-1"}], operations)
    with pytest.raises(RuntimeError, match="holds no task"):
        batch_route.checked([{"operation": "batches.finish", "batch": "batch-1"}], operations)


def decide(line, run):
    return next(d for d in batch_route_build.DECISIONS if d.line == line).decide(run)


def test_resume_builds_the_running_or_submits_the_done(monkeypatch, tmp_path):
    monkeypatch.setattr(batch_queries, "unfixed", lambda root, _b: [])
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "nothing_to_build", lambda root, task: False)
    running = batch_route_build.Run(tmp_path, batch("building", "done", "running"))
    built = decide("batches#r398", running)
    assert [(r["operation"], r["task"]) for r in built] == [("implementers.build", "t2")]
    assert "batch brief" in built[0]
    assert decide("batches#r370", running) is None
    assert decide("batches#r411", running) is None
    done = batch_route_build.Run(tmp_path, batch("building", "done", "done"))
    assert decide("batches#r398", done) is None
    assert decide("batches#r411", done) == [{"operation": "batches.submit", "batch": "batch-1"}]


def test_resume_finishes_a_running_task_with_nothing_to_build(monkeypatch, tmp_path):
    """r370 (i1420): a running task whose item holds no requirement and no chore is finished, no build asked."""
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "nothing_to_build", lambda root, task: task.item == "b1")
    run = batch_route_build.Run(tmp_path, batch("building", "running", "running"))
    assert decide("batches#r370", run) == [{"operation": "batches.finish", "batch": "batch-1", "task": "t1",
                                            "item": "b1"}]
    assert [r["task"] for r in decide("batches#r398", run)] == ["t2"]
    assert decide("batches#r370", batch_route_build.Run(tmp_path, batch("in-review", "running"))) is None


def test_resume_asks_no_build_of_a_task_already_built(monkeypatch, tmp_path):
    """r396-r398 (i1484): of three running tasks, the one built is finished; the one amended alone and the one no kept
    change cites are built, each by its own line."""
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "nothing_to_build", lambda root, task: False)
    monkeypatch.setattr(batch_queries, "built", lambda root, _batch, held: {"t1"} & {t.task for t in held})
    monkeypatch.setattr(batch_queries, "amended", lambda root, _batch, task: task.task in ("t1", "t2"))
    run = batch_route_build.Run(tmp_path, batch("building", "running", "running", "running"))
    asked = {line: [(r["operation"], r["task"]) for r in decide("batches#%s" % line, run)]
             for line in ("r397", "r396", "r398")}
    assert asked == {"r397": [("batches.finish", "t1")], "r396": [("implementers.build", "t2")],
                     "r398": [("implementers.build", "t3")]}


def test_a_refused_finish_repaired_then_parked(monkeypatch, tmp_path):
    b = batch("building", "running")
    run = batch_route_build.Run(tmp_path, b, b.tasks[0], names=["file:src/a.py"], reasons=["chore breaking"])
    monkeypatch.setattr(batch_route_build.batch_refusals, "kept", lambda root, _key: {"reason": "r", "count": 2})
    monkeypatch.setattr(run, "kept_change", lambda branch=None: "abc1234" if branch == "batch-1-b1" else None)
    brief = str(batch_route_build.batch_driver.path(tmp_path, "batch-1"))
    assert decide("batches#r362", run) == [{"operation": "implementers.repair", "batch": "batch-1", "task": "t1",
                                            "item": "b1", "file": ["src/a.py"], "branch": "batch-1-b1",
                                            "kept change": "abc1234", "scenario": [], "failure": [], "test": [],
                                            "refused finish": 2, "batch brief": brief, "answer": None}]
    broke = batch_route_build.Run(tmp_path, b, b.tasks[0], reasons=["breaking scenario"],
                                  names=["scenario:t.py::s", "failure:E  assert 1 == 2"])
    monkeypatch.setattr(broke, "kept_change", lambda branch=None: "abc1234")
    found = decide("batches#r361", broke)[0]
    assert (found["file"], found["scenario"], found["failure"]) == ([], ["t.py::s"], ["E  assert 1 == 2"])
    assert decide("batches#r290", run) is None
    monkeypatch.setattr(batch_route_build.batch_refusals, "kept", lambda root, _key: {"reason": "r", "count": 3})
    assert decide("batches#r362", run) is None
    assert [(r["operation"], r["item"]) for r in decide("batches#r290", run)] == [("batches.park", "b1")]


def test_a_breaking_test_is_repaired_by_r465_only_where_it_reads_a_touched_file(monkeypatch, tmp_path):
    """r361, r465 (i1516): a failed test that reads a file the kept change touches is repaired by r465, any other by
    r361; a branch git cannot read touches nothing."""
    b = batch("building", "running")
    broke = batch_route_build.Run(tmp_path, b, b.tasks[0], reasons=["breaking scenario"],
                                  names=["scenario:t.py::s", "failure:E  assert 1 == 2"])
    monkeypatch.setattr(broke, "kept_change", lambda branch=None: "abc1234")
    monkeypatch.setattr(batch_route_build.batch_refusals, "kept", lambda root, _key: {"reason": "r", "count": 1})
    assert decide("batches#r465", broke) is None and decide("batches#r361", broke)
    monkeypatch.setitem(batch_route_build.batch_route_reads.GUARDS, "batches#r465", lambda run: True)
    monkeypatch.setitem(batch_route_build.batch_route_reads.GUARDS, "batches#r361", lambda run: False)
    assert decide("batches#r465", broke)[0]["scenario"] == ["t.py::s"] and decide("batches#r361", broke) is None


def test_an_abandoned_batch_ends_its_run_refused(tmp_path):
    run = batch_route_build.Run(tmp_path, batch("abandoned", "done"))
    assert decide("batches#r337", run) == {"ends": {"outcome": "refused", "reason": "batch abandoned"}}
    assert next(d for d in batch_route_build.DECISIONS if d.line == "batches#r337").exit == "refused"     # r333


def test_a_finish_or_park_submits_once_every_task_of_an_item_still_in_it_is_done(monkeypatch, tmp_path):
    b = batch("building", "done", "running")
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: task.item != "b2")     # b2 parked
    submit = [{"operation": "batches.submit", "batch": "batch-1"}]
    assert decide("batches#r400", batch_route_build.Run(tmp_path, b, b.tasks[0])) == submit
    assert decide("batches#r401", batch_route_build.Run(tmp_path, b, item="b2")) == submit
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    assert decide("batches#r400", batch_route_build.Run(tmp_path, b, b.tasks[0])) is None
    assert decide("batches#r401", batch_route_build.Run(tmp_path, b, item="b2")) is None
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: False)     # every item parked
    assert decide("batches#r401", batch_route_build.Run(tmp_path, b, item="b2")) is None


def test_a_refused_build_repair_or_correction_parks_with_the_implementers_question(monkeypatch, tmp_path):
    b = batch("building", "running")
    asked = ["open question"], ["question:Which one?"]
    monkeypatch.setattr(batch_route_settle, "answered", lambda run: True)
    for line in ("batches#r550", "batches#r551"):
        run = batch_route_build.Run(tmp_path, b, b.tasks[0], reasons=asked[0], names=asked[1])
        assert decide(line, run) == [{"operation": "batches.park", "batch": "batch-1", "item": "b1",
                                      "question": "Which one?"}]
    run = batch_route_build.Run(tmp_path, b, b.tasks[0], "b1", finding="f1", reasons=asked[0], names=asked[1])
    assert decide("batches#r558", run) == [{"operation": "batches.park", "batch": "batch-1", "item": "b1",
                                            "question": "Which one?"}]
