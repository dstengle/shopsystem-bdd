"""batches.run's compiled graph run over i1358's seven paths (i1385, decision 0193 design H): the program `spec compile
--target langgraph` writes, run by its own main over a fixture batch, its agents scripted, its script commands stubbed
and `work batch route` real (batches_run_paths_testing). Each path ends at its exit with the run's outcome, the batch
submitted once a round: built to awaiting-merge; a finish refused three times, then its item parked; a submit refused
for two conflicting tasks, the later repaired; two review rounds with fix-now findings, then a clean one; an item
parked on its implementer's question; every item parked, the batch abandoned; and two tasks holding one kept change
citing no item, merged into the later, only its own task repaired."""
import pytest
from backlog_chore import BREAKING
from backlog_items import find
from batch_testing import commit_on
from batches_run_paths_testing import BATCH, World, compiled, run

UNFOUND = pytest.mark.xfail(strict=True, reason=(
    "defect: the program routes an implementers.correct node run with no --finding: langgraph_runtime.spelled spells "
    "its request's `review finding` as `--review finding`, an option work batch route does not take, so the route "
    "refuses it with `finding not named`"))
UNASKED = pytest.mark.xfail(strict=True, reason=(
    "defect: an agent's reply, prose ending with the JSON its prompt asks for, is written whole as the route's "
    "--reply, which batch_route.reply reads as plain text: the open question's reason is lost and the route refuses "
    "the refused build with `graph node outcome no graph transition takes`"))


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


@UNFOUND
def test_two_review_rounds_with_fix_now_findings_then_a_clean_one(source, tmp_path):
    world = World(tmp_path, ["i1"], rounds=[["i1"], ["i1"]])
    outcome(run(source, world), "done")
    assert ran(world, "correct") == ["correct f1", "correct f2"] and world.reviews == 3
    assert len(submits(world)) == 3 and world.batch().status == "awaiting-merge"


@UNASKED
def test_an_item_parked_on_its_implementer_s_question(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"], asks={"i2": "Which reading is meant?"})
    outcome(run(source, world), "done")
    assert "batch park %s i2 --question Which reading is meant?" % BATCH in world.calls
    assert status(world, "i2") == "needs-input" and len(submits(world)) == 1


@UNASKED
def test_every_item_parked_abandons_the_batch(source, tmp_path):
    world = World(tmp_path, ["i1"], asks={"i1": "Which reading is meant?"})
    outcome(run(source, world), "refused", "batch abandoned")
    assert world.batch().status == "abandoned" and submits(world) == []


def test_two_tasks_holding_one_merged_uncited_commit_repair_only_its_own(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"])
    world.commit("%s-i1" % BATCH, "i1-bare", "bare\n")
    world.merge("%s-i2" % BATCH, "%s-i1" % BATCH, "i2")
    outcome(run(source, world), "done")
    assert ran(world, "repair") == ["repair t1"]
    assert len(submits(world)) == 2 and world.batch().status == "awaiting-merge"
