"""batches.run's compiled graph run over i1358's seven paths (i1385, decision 0193 design H): the graph `spec compile
--target langgraph` writes, run by its own main over a fixture batch, its agents scripted, its script commands stubbed
and `work batch route` real (batches_run_paths_testing). Each path ends at its exit with the run's outcome, the batch
submitted once a round: built to awaiting-merge; a finish refused three times, then its item parked; a submit refused
for two conflicting tasks, the later repaired; two review rounds with fix-now findings, then a clean one; an item
parked on its implementer's question, or its task carrying on with the settler's answer (i1815); every item
parked, the batch abandoned; and two tasks holding one kept change citing no item, merged into the later, only
its own task repaired (its finish refused for it, as the shop's is, so the batch is submitted once). The
finish stub alone refuses a commit citing no item as `work batch done` does."""
import pytest
from backlog_chore import BREAKING
from backlog_items import find
from batch_tasks import UNCITED
from batch_testing import commit_on
from batches_run_paths_testing import BATCH, World, compiled, run


@pytest.fixture(scope="module")
def source(tmp_path_factory):
    return compiled(tmp_path_factory.mktemp("compiled"))


def submits(world):
    return [c for c in world.calls if c.startswith("batch review ")]


def ran(world, *kinds):
    return [c for c in world.calls if c.split(" ")[0] in kinds]


def outcome(final, expected, reason=None):
    assert final.get("outcome") == expected, final.get("errors") or final.get("trace")
    assert final.get("reason") == reason
    assert len(final["exits"]) == 1, final["exits"]


def status(world, item):
    return find(world.root, item).status


def test_a_batch_built_to_awaiting_merge(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"])
    outcome(run(source, world), "done")
    assert sorted(ran(world, "build")) == ["build t1", "build t2"]
    assert len(submits(world)) == 1 and world.batch().status == "awaiting-merge"


def test_a_finish_refused_three_times_parks_its_item(source, tmp_path):
    refusal = (BREAKING, ["file:src/i1.txt"])
    world = World(tmp_path, ["i1", "i2"], refusals={"t1": [refusal] * 3})
    outcome(run(source, world), "done")
    assert world.calls.count("batch done %s t1" % BATCH) == 3 and ran(world, "repair") == ["repair t1"] * 2
    assert status(world, "i1") == "needs-input" and status(world, "i2") == "in-batch"
    assert len(submits(world)) == 1 and world.batch().status == "awaiting-merge"


def test_a_submit_refused_for_two_conflicting_tasks_repairs_the_later(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"])
    for item in ("i1", "i2"):
        commit_on(world.root, "%s-%s" % (BATCH, item), "src/shared.txt", "%s\n" % item, "shared\n\nItem: %s" % item)
    outcome(run(source, world), "done")
    assert ran(world, "repair") == ["repair t2"]
    assert len(submits(world)) == 2 and world.batch().status == "awaiting-merge"


def test_two_review_rounds_with_fix_now_findings_then_a_clean_one(source, tmp_path):
    world = World(tmp_path, ["i1"], rounds=[["i1"], ["i1"]])
    outcome(run(source, world), "done")
    assert ran(world, "correct") == ["correct f1", "correct f2"] and world.reviews == 3
    assert len(submits(world)) == 3 and world.batch().status == "awaiting-merge"


def test_an_item_parked_on_its_implementer_s_question(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"], asks={"i2": "Which reading is meant?"})
    outcome(run(source, world), "done")
    assert "batch park %s i2 --question Which reading is meant?" % BATCH in world.calls
    assert status(world, "i2") == "needs-input" and len(submits(world)) == 1


def test_a_question_settled_has_the_same_task_carry_on(source, tmp_path):
    """i1815: the only item's question settled, its task repaired with the answer and the batch never abandoned; the
    question and its answer are kept on the item."""
    world = World(tmp_path, ["i1"], asks={"i1": "Which reading is meant?"}, answers={"i1": "The first."})
    outcome(run(source, world), "done")
    assert ran(world, "build", "settle", "repair", "batch park") == ["build t1", "settle t1", "repair t1"]
    assert status(world, "i1") == "in-batch" and world.batch().status == "awaiting-merge"
    assert 'settled on %s t1: asked "Which reading is meant?"; answered "The first."' % BATCH in find(
        world.root, "i1").sections["Notes"]


def test_a_second_question_on_a_task_parks_its_item(source, tmp_path):
    """i1815: the task that asks again once it has an answer is not settled again, so none goes round without end."""
    world = World(tmp_path, ["i1", "i2"], asks={"i2": "Which reading is meant?"}, answers={"i2": "The first."},
                  again=("i2",))
    outcome(run(source, world), "done")
    assert ran(world, "settle", "repair") == ["settle t2", "repair t2"]
    assert status(world, "i2") == "needs-input" and world.batch().status == "awaiting-merge"


def test_a_question_on_a_finding_settled_has_the_finding_corrected(source, tmp_path):
    """i1820: the correction's question settled and kept on the item, the same finding corrected with the answer."""
    world = World(tmp_path, ["i1"], rounds=[["i1"]], asks={"i1": "Which reading is meant?"},
                  answers={"i1": "The first."}, on="correct")
    outcome(run(source, world), "done")
    assert ran(world, "correct", "settle", "repair", "batch park") == ["correct f1", "settle t1", "correct f1"]
    assert status(world, "i1") == "in-batch" and world.batch().status == "awaiting-merge"
    assert 'settled on %s t1: asked "Which reading is meant?"; answered "The first."' % BATCH in find(
        world.root, "i1").sections["Notes"]


def test_a_settler_amending_the_item_of_a_finding_has_its_task_finished_before_the_batch_is_submitted(source, tmp_path):
    """i1820: the amendment sets the done task running, so the corrected finding's task is finished again, then the batch
    submitted once a round, up to awaiting-merge."""
    world = World(tmp_path, ["i1", "i2"], rounds=[["i1"]], asks={"i1": "Which reading is meant?"},
                  answers={"i1": "The first."}, on="correct", amends=("i1",))
    outcome(run(source, world), "done")
    assert ran(world, "correct", "settle", "repair") == ["correct f1", "settle t1", "correct f1"]
    after = world.calls[len(world.calls) - 1 - world.calls[::-1].index("correct f1"):]
    assert [c for c in after if c.startswith(("batch done", "batch review "))] == [
        "batch done %s t1" % BATCH, "batch review %s" % BATCH]
    assert status(world, "i1") == "in-batch" and world.batch().status == "awaiting-merge"


def test_a_finding_the_settler_s_amendment_settles_is_corrected_with_no_commit_of_its_own(source, tmp_path):
    """i1820: the correction after the amendment completes with nothing left to commit, and the batch still reaches
    awaiting-merge."""
    world = World(tmp_path, ["i1", "i2"], rounds=[["i1"]], asks={"i1": "Which reading is meant?"},
                  answers={"i1": "The first."}, on="correct", amends=("i1",), settled=("i1",))
    outcome(run(source, world), "done")
    assert ran(world, "correct", "settle", "repair") == ["correct f1", "settle t1", "correct f1"]
    assert len(submits(world)) == 2 and world.batch().status == "awaiting-merge"


def test_a_second_question_on_a_finding_parks_its_item(source, tmp_path):
    """i1820: the correction that asks again once its task has an answer is not settled again."""
    world = World(tmp_path, ["i1", "i2"], rounds=[["i2"]], asks={"i2": "Which reading is meant?"},
                  answers={"i2": "The first."}, again=("i2",), on="correct")
    outcome(run(source, world), "done")
    assert ran(world, "correct", "settle") == ["correct f1", "settle t2", "correct f1"]
    assert status(world, "i2") == "needs-input" and world.batch().status == "awaiting-merge"


def test_every_item_parked_abandons_the_batch(source, tmp_path):
    world = World(tmp_path, ["i1"], asks={"i1": "Which reading is meant?"})
    outcome(run(source, world), "refused", "batch abandoned")
    assert world.batch().status == "abandoned" and submits(world) == []


def test_two_tasks_holding_one_merged_uncited_commit_repair_only_its_own(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"])
    world.commit("%s-i1" % BATCH, "i1-bare", "bare\n")
    world.merge("%s-i2" % BATCH, "%s-i1" % BATCH, "i2")
    outcome(run(source, world), "done")
    assert ran(world, "repair") == ["repair t1"] and world.calls.count("batch done %s t1" % BATCH) == 2
    assert len(submits(world)) == 1 and world.batch().status == "awaiting-merge"


def test_the_finish_stub_refuses_a_commit_citing_no_item(tmp_path):
    world = World(tmp_path, ["i1"])
    bare = world.commit("%s-i1" % BATCH, "i1-bare", "bare\n")
    said = world.finish(BATCH, "t1")
    assert said["outcome"] == "refused", said
    [error] = said["errors"]
    kind, _, sha = error["names"][0].partition(":")
    assert error["reason"] == UNCITED and kind == "kept change" and bare.startswith(sha) and len(error["names"]) == 1
    assert world.task("t1").status == "running"
