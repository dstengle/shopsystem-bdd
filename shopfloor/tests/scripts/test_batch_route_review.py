"""batch_route_review (decision 0193, i1381): the routing decisions of batches.run's submit, brief, review, conclude and
correct lines, each request holding every thing its operation takes; a refused submit's repairs are the ones the
queries `work batch next` shares name (r341, r342) while the batch's submit is refused at most twice in a row, its
item parked at the third (r343, r339); a concluded review corrects its open `fix now` findings (r312), as a
resumed batch does once its every task is done (r412), or, leaving none open, ends the run done at its exit node (r287)."""
from types import SimpleNamespace

import batch_corrections
import batch_queries
import batch_refusals
import batch_route
import batch_route_build
import batch_route_review
from batch_plan import Batch, Task
from plumbing import plugin_home


def batch(status, *items, pr=None):
    tasks = [Task("t%d" % k, item, "done", "batch-1-%s" % item) for k, item in enumerate(items, 1)]
    return Batch("batch-1", "batch/x/batch-1", status, "main", "abc", "batch-1", pr, tasks)


def decide(line, run):
    return next(d for d in batch_route_build.DECISIONS if d.line == line).decide(run)


def test_every_member_line_of_batches_run_has_a_routing_decision():
    import spec_graph
    lines = {d.line for d in batch_route_build.DECISIONS}
    assert set(spec_graph.members(plugin_home.PLACE, "batches.run")) <= lines


def test_every_request_holds_what_its_operation_takes(monkeypatch, tmp_path):
    operations = batch_route._operations(plugin_home.PLACE)
    assert operations["implementers.repair"] == ["task", "file", "branch", "kept change", "scenario", "failure",
                                                 "refused finish", "batch brief", "answer", "test"]
    assert operations["reviews.conclude"] == ["review", "batch"]
    b = batch("building", "b1", "b2", pr="https://x/pull/1")
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "unfixed", lambda root, _b: [SimpleNamespace(fid="f1", item="b2")])
    monkeypatch.setattr(batch_queries, "uncited", lambda root, _b, held: [(held[0], 'abc1234 "a subject"')])
    monkeypatch.setattr(batch_queries, "conflict", lambda root, held: (held[1], held[0], ["src/a.py"]))
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": None, "count": 1})
    run = batch_route_build.Run(tmp_path, b, b.tasks[1], reply="reply.md", names=["kept change:abc1234"])
    for line in ("batches#r284", "batches#r285", "batches#r267", "batches#r312", "batches#r555", "batches#r341",
                 "batches#r342", "batches#r412"):
        assert batch_route.checked(decide(line, run), operations), line
    assert decide("batches#r285", run)[0]["change"] == "https://x/pull/1"
    assert decide("batches#r267", run) == [{"operation": "reviews.conclude", "batch": "batch-1", "review": "reply.md"}]
    assert decide("batches#r312", run) == [{"operation": "implementers.correct", "batch": "batch-1",
                                            "review finding": "f1", "item": "b2", "branch": "batch-1-b2",
                                            "answer": None}]


def test_a_corrected_finding_finishes_a_reopened_task_before_the_batch_is_submitted(monkeypatch, tmp_path):
    """i1820: an amendment made as the finding's question was settled leaves the task running, which a submit refuses."""
    b, still = batch("building", "b1", "b2"), []
    monkeypatch.setattr(batch_queries, "unfixed", lambda root, _b: still)
    run = batch_route_build.Run(tmp_path, b, b.tasks[1], "b2", finding="f1")
    assert decide("batches#r555", run) and decide("batches#r570", run) is None
    b.tasks[1].status = "running"
    assert decide("batches#r555", run) is None
    made = decide("batches#r570", run)
    assert made == [{"operation": "batches.finish", "batch": "batch-1", "task": "t2", "item": "b2"}]
    assert batch_route.checked(made, batch_route._operations(plugin_home.PLACE))
    monkeypatch.setattr(batch_corrections, "kept", lambda root, name: ["f1", "f2", "f3"])
    still[:] = [SimpleNamespace(fid="f3", item="b1"), SimpleNamespace(fid="f4", item="b2")]
    assert decide("batches#r570", run) == made       # another item's correction, and a finding with none kept
    still.append(SimpleNamespace(fid="f2", item="b2"))
    assert decide("batches#r570", run) is None       # r570 (i1842): its other finding's correction is under way
    still[:] = [SimpleNamespace(fid="f1", item="b2")]
    assert decide("batches#r570", run) is None       # the finding itself is not corrected


def test_a_refused_submit_repairs_the_tasks_work_batch_next_names(monkeypatch, tmp_path):
    b = batch("building", "b1", "b2")
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": "why", "count": 2})
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "uncited", lambda root, _b, held: [(t, 'abc1234 "a subject"') for t in held])
    run = batch_route_build.Run(tmp_path, b, reasons=[batch_route_review.UNCITED])
    assert [(r["task"], r["kept change"], r["branch"]) for r in decide("batches#r342", run)] == [
        ("t1", "abc1234", "batch-1-b1"), ("t2", "abc1234", "batch-1-b2")]
    monkeypatch.setattr(batch_queries, "uncited", lambda root, _b, held: None)
    assert decide("batches#r342", run) is None
    monkeypatch.setattr(batch_queries, "conflict", lambda root, held: (held[1], held[0], ["src/a.py"]))
    run = batch_route_build.Run(tmp_path, b, names=["kept change:def5678"])
    assert [(r["task"], r["file"], r["branch"], r["kept change"]) for r in decide("batches#r341", run)] == [
        ("t2", ["src/a.py"], "batch-1-b1", "def5678")]
    monkeypatch.setattr(batch_queries, "conflict", lambda root, held: None)
    assert decide("batches#r341", run) is None


def test_a_third_refused_submit_in_a_row_parks_the_item_naming_the_reason(monkeypatch, tmp_path):
    b = batch("building", "b1", "b2")
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "uncited", lambda root, _b, held: [(held[1], 'abc1234 "a subject"')])
    monkeypatch.setattr(batch_queries, "conflict", lambda root, held: (held[1], held[0], ["src/a.py"]))
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": "why", "count": 2})
    run = batch_route_build.Run(tmp_path, b)
    for repair, park in (("batches#r341", "batches#r343"), ("batches#r342", "batches#r339")):
        assert decide(repair, run) and decide(park, run) is None
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": "why", "count": 3})
    for repair, park in (("batches#r341", "batches#r343"), ("batches#r342", "batches#r339")):
        assert decide(repair, run) is None
        found = decide(park, run)
        assert [(r["operation"], r["item"]) for r in found] == [("batches.park", "b2")], found
        assert "work batch review refused batch-1 3 times in a row" in found[0]["question"]
        assert found[0]["question"].endswith(": why"), found


def test_a_concluded_review_corrects_or_ends_the_run_done(monkeypatch, tmp_path):
    monkeypatch.setattr(batch_queries, "unfixed", lambda root, _b: [])
    monkeypatch.setattr(batch_route_review.batch_findings, "open_findings", lambda root, name: [])
    done = batch_route_build.Run(tmp_path, batch("awaiting-merge", "b1", pr="https://x/pull/1"))
    assert decide("batches#r312", done) is None
    assert decide("batches#r287", done) == {"ends": {"outcome": "done", "reason": None}}
    assert next(d for d in batch_route_build.DECISIONS if d.line == "batches#r287").exit == "done"
    monkeypatch.setattr(batch_route_review.batch_findings, "open_findings", lambda root, name: ["f1"])
    assert decide("batches#r287", done) is None


def test_a_resumed_batch_corrects_its_findings_once_every_task_is_done(monkeypatch, tmp_path):
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_queries, "unfixed", lambda root, _b: [SimpleNamespace(fid="f1", item="b2")])
    run = batch_route_build.Run(tmp_path, batch("building", "b1", "b2"))
    assert decide("batches#r412", run) == [{"operation": "implementers.correct", "batch": "batch-1",
                                            "review finding": "f1", "item": "b2", "branch": "batch-1-b2",
                                            "answer": None}]
    assert decide("batches#r411", run) is None
    run.batch.tasks[0].status = "running"
    assert decide("batches#r412", run) is None and decide("batches#r411", run) is None


def test_a_breaking_scenario_repairs_every_task_of_each_item_whose_scenario_broke(monkeypatch, tmp_path):
    """r344 (f1): with a scenario of b1 and one of b2 broken, the tasks of both items are repaired."""
    b = batch("building", "b1", "b2", "b3")
    broken = ["q/test_q.py::test_b1", "q/test_q.py::test_b2"]
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_route_review.batch_broken, "failed", lambda root, _b: broken)
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": None, "count": 0})
    monkeypatch.setattr(batch_route_review.batch_broken, "_ids", lambda root, task: [task.item])
    monkeypatch.setattr(batch_route_review.batch_broken, "_scenario_tests",
                        lambda root, _b, ids: {("q/test_q.py", "test_" + i) for i in ids})
    run = batch_route_build.Run(tmp_path, b, reasons=[batch_route_review.BREAKING])
    found = decide("batches#r344", run)
    assert [(r["task"], r["item"], r["file"]) for r in found] == [
        ("t1", "b1", ["q/test_q.py"]), ("t2", "b2", ["q/test_q.py"])], found
    assert [decide("batches#r%d" % n, run) for n in (460, 461, 373)] == [None] * 3


def test_a_scenario_of_no_item_repairs_the_tasks_that_break_it_and_the_last_for_what_they_break_together(
        monkeypatch, tmp_path):
    """r460, r461 (i1560): each test to the tasks in whose own workspace it fails, with its own failure, one that fails
    in none to the last task with the batch's branch; a last task both repair is repaired once, with that branch."""
    b, (one, two) = batch("building", "b1", "b2", "b3"), ("a.py::one", "a.py::two")
    count, own = {"reason": None, "count": 1}, {"t2": [one]}
    monkeypatch.setattr(batch_queries, "in_batch", lambda root, task: True)
    monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: count)
    monkeypatch.setattr(batch_route_review.batch_broken, "tasks_of", lambda *_: [])
    monkeypatch.setattr(batch_route_review.batch_broken, "alone", lambda *_: own)
    run = batch_route_build.Run(tmp_path, b, reasons=[batch_route_review.BREAKING], names=[
        "scenario:" + one, "scenario:" + two, "failure:1 == 2", "failure:3 == 4", "alone:a.py::fine"])

    def repairs():
        made = [dict(r, lines=[line]) for line in ("batches#r461", "batches#r460") for r in decide(line, run) or []]
        return [(r["task"], r["scenario"], r["failure"], r["branch"]) for r in batch_route.merged(made)]
    assert repairs() == [("t3", [two], ["3 == 4"], "batch-1"), ("t2", [one], ["1 == 2"], "batch-1-b2")]
    own["t1"] = [one, two]
    assert repairs() == [("t1", [one, two], ["1 == 2", "3 == 4"], "batch-1-b1"), ("t2", [one], ["1 == 2"], "batch-1-b2")]
    own.clear()
    own["t3"] = [one]
    assert repairs() == [("t3", [two, one], ["3 == 4", "1 == 2"], "batch-1")]
    count["count"] = 2
    assert repairs() == [] and decide("batches#r373", run)["ends"]["names"] == ["scenario:" + one, "scenario:" + two]


def test_a_conclude_refused_outside_the_findings_form_is_mended_then_reviewed_again_once(monkeypatch, tmp_path):
    """r451, r452 (i1494): the first refusal in a row mends the review with every slip it names, where the review folder
    holds the reply, the second reviews the pull request again, each with the brief, and at the third none does."""
    import batch_findings
    b = batch("in-review", "b1", pr="https://x/pull/1")
    run = batch_route_build.Run(tmp_path, b, reasons=[batch_findings.OUTSIDE],
                                names=["file:x", "slip:one: two", "slip:three", "place:a.py:1"])
    folder = tmp_path / "batch-1-review-1"
    monkeypatch.setattr(batch_findings, "reviews", lambda root, _b: [])
    monkeypatch.setattr(batch_findings, "scratch", lambda root, _b, _k: folder)
    brief, reply = str(folder / "brief.md"), folder / "findings.md"

    def at(count):
        monkeypatch.setattr(batch_refusals, "kept", lambda root, _key: {"reason": batch_findings.OUTSIDE, "count": count})
        return decide("batches#r451", run), decide("batches#r452", run)
    assert at(1) == (None, None)       # no findings file that holds a reply
    folder.mkdir()
    reply.write_text("The reply.")
    again = [{"operation": "reviews.review", "batch": "batch-1", "change": "https://x/pull/1", "review brief": brief}]
    assert at(1) == ([{"operation": "reviews.mend", "batch": "batch-1", "review": str(reply),
                       "slip": ["one: two", "three"], "review brief": brief}], None)
    assert decide("batches#r381", run) is None and decide("batches#r511", run) is None
    assert at(2) == (None, again)
    assert at(3) == (None, None)
    assert decide("batches#r454", run) == again
