"""`measure review batches` (b1157, measurement r16): only the batches from the one named on, each batch's newest
measurement, a review of the same batches kept as one record and never read as a batch's measurement, a word that is
no batch and a range with no measurement refused, and a figure whose values alternate standing apart nowhere."""

import measure_batch_show
import measure_review
import shop_run
from measure_batch_testing import FIGURES, write_measurement


def measure(repo, *args):
    return shop_run.run("measure", *args, cwd=repo, timeout=60)


def batch(name, cost, **more):
    return dict(FIGURES, batch=name, cost=cost, cost_by_role={"planning": dict(FIGURES["cost_by_role"]["planning"],
                                                                               cost=cost)}, **more)


def trend(record_text, figure):
    import json
    found = json.loads(record_text.split("```json\n", 1)[1].split("\n```", 1)[0])
    return next(t for t in found["trends"] if t["figure"] == figure), found


def test_the_batches_since_one_their_newest_measurements(backlog_repo):
    write_measurement(backlog_repo, "2026-11-01", batch("batch-2", 9.0))
    write_measurement(backlog_repo, "2026-11-02", batch("batch-3", 1.0))
    write_measurement(backlog_repo, "2026-11-03", batch("batch-3", 2.0))
    write_measurement(backlog_repo, "2026-11-04", batch("batch-10", 3.0))
    done = measure(backlog_repo, "review", "batches", "--batch", "batch-3")
    assert done.returncode == 0, done.stderr
    record = backlog_repo / done.stdout.strip().splitlines()[-1]
    assert record.name.endswith("-operational-review-batch-3-to-batch-10.md"), record
    found, whole = trend(record.read_text(), "cost of planning")
    assert whole["batches"] == ["batch-3", "batch-10"]
    assert found["values"] == {"batch-3": 2.0, "batch-10": 3.0} and found["moved"] == 0.5, found
    assert done.stdout.splitlines()[0] == "trends"
    again = measure(backlog_repo, "review", "batches", "--batch", "batch-3")
    assert again.returncode == 0 and again.stdout == done.stdout, again.stderr
    assert measure_batch_show.resolve(backlog_repo, "batch-10").name == "2026-11-04-batch-10.md"


def test_no_batch_and_no_measurement_are_refused(backlog_repo):
    write_measurement(backlog_repo, "2026-11-01", batch("batch-2", 1.0))
    done = measure(backlog_repo, "review", "batches", "--batch", "b2")
    assert done.returncode == 1 and "b2 is not a batch" in done.stderr, done.stderr
    done = measure(backlog_repo, "review", "batches", "--batch", "batch-3")
    assert done.returncode == 1 and "no measurement of batch-3" in done.stderr, done.stderr


def test_an_outlier_stands_apart_and_an_alternating_figure_has_none():
    values = {"batch-%d" % k: v for k, v in enumerate([1.0, 1.1, 0.9, 1.0, 9.0], 1)}
    flips = {"batch-%d" % k: v for k, v in enumerate([0, 1, 0, 1, 0], 1)}
    standing = measure_review.outliers([{"figure": "cost", "values": values}, {"figure": "fix rounds", "values": flips},
                                        {"figure": "few", "values": {"batch-1": 1, "batch-2": 50}}])
    assert [(o["figure"], o["batch"]) for o in standing] == [("cost", "batch-5")], standing


def test_each_tool_run_is_one_kind_of_run_none_a_sum_of_others():
    import measure_review_figures
    runs = [{"kind": "done", "seconds": 30, "passed": True}, {"kind": "review", "seconds": 50, "passed": True}]
    found = measure_review_figures.figures(dict(FIGURES, test_runs=runs, test_time_seconds=80))
    tools = [(name, value) for kind, name, value in found if kind == "tool run"]
    assert tools == [("done runs", 30), ("review runs", 50)], tools
