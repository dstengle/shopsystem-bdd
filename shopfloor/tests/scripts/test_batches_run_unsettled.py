"""batches.run's compiled graph where a settler amends an item another depends on, or gives the run no way on (i1834,
batches r559-r565), over batches_run_paths_testing's fixture batch: the dependent's task, done when the amendment
reopens it, finished again once the amended item's own task is, and the batch submitted once; a settler that breaks,
and one that refuses with no reason or for a dependent's uncommitted change, its item parked and the rest delivered."""
import json
import time

import pytest
from batch_testing import commit_on
from batch_waiting import TRAILER
from batches_run_paths_stubs import BATCH, Stop
from batches_run_paths_testing import World, compiled, run
from test_batches_run_paths import outcome, ran, status, submits

QUESTION = "Which reading is meant?"


@pytest.fixture(scope="module")
def source(tmp_path_factory):
    return compiled(tmp_path_factory.mktemp("compiled"))


class Amending(World):
    """The settler of i1's question amends i1 once the task of i2, which depends on it, is done: i2's task running
    again, its branch holding the amendment's commit as `work batch amend` makes it."""

    def claude(self, args, **kwargs):
        if args[args.index("--agent") + 1] == "question-settler":
            for _ in range(3000):
                if self.task("t2").status == "done":
                    break
                time.sleep(0.01)
            with self.lock:
                held = self.batch()
                held.tasks[1].status = "running"
                self.save(held)
                commit_on(self.root, "%s-i2" % BATCH, "lines/i2.txt", "amended\n",
                          "%s: the requirement lines of i1 amended\n\nApplied: %s\nItem: i2\nItem: i1\n%s: i1" % (
                              BATCH, held.forked_from, TRAILER))
        return super().claude(args, **kwargs)


class Refusing(World):
    """The settler refuses with what `refusal` holds."""
    refusal = None

    def agent(self, agent, prompt):
        said = super().agent(agent, prompt)
        return said if agent != "question-settler" else "I stop.\n\n%s" % json.dumps(
            dict(self.refusal, outcome="refused"))


def test_a_done_task_an_amendment_reopened_is_finished_again_and_the_batch_submitted_once(source, tmp_path):
    world = Amending(tmp_path, ["i1", "i2"], asks={"i1": QUESTION}, answers={"i1": "The first."})
    outcome(run(source, world), "done")
    finishes = [c for c in world.calls if c.startswith("batch done ")]
    assert finishes == ["batch done %s %s" % (BATCH, t) for t in ("t2", "t1", "t2")]
    assert ran(world, "build", "repair").count("build t2") == 1 and "repair t2" not in world.calls
    assert len(submits(world)) == 1 and world.batch().status == "awaiting-merge"


def test_a_settler_that_breaks_parks_its_item_and_the_rest_is_delivered(source, tmp_path):
    world = World(tmp_path, ["i1", "i2"], asks={"i1": QUESTION}, stop=Stop("settlers.settle", "broken"))
    outcome(run(source, world), "done")
    assert "batch park %s i1 --question %s" % (BATCH, QUESTION) in world.calls
    assert status(world, "i1") == "needs-input" and status(world, "i2") == "in-batch"
    assert len(submits(world)) == 1 and world.batch().status == "awaiting-merge"


@pytest.mark.parametrize("refusal, why", [
    ({}, ""), ({"reason": "uncommitted change in a dependent workspace"},
               " (uncommitted change in a dependent workspace)")])
def test_a_settler_that_refuses_parks_its_item_and_the_rest_is_delivered(source, tmp_path, refusal, why):
    world = Refusing(tmp_path, ["i1", "i2"], asks={"i1": QUESTION})
    world.refusal = refusal
    outcome(run(source, world), "done")
    assert "batch park %s i1 --question %s%s" % (BATCH, QUESTION, why) in world.calls
    assert status(world, "i1") == "needs-input" and world.batch().status == "awaiting-merge"
