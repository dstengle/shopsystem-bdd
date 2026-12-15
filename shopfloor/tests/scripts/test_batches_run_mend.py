"""A review whose reply is outside the findings form, over batches.run's compiled graph (batches r451-r454, i1494), on
batches_run_paths_testing's fixture batch, its first replies `unformed`: the first refused conclude has the same
session's reviewer mend its reply, told the slips the refusal names, and the mended reply is concluded; a second in a
row has a fresh reviewer read the change. A mend that ends other than done is a failed one and has the change reviewed
afresh."""
import json
import os

import batch_driving
import batch_refusals
import langgraph_log
import pytest
from batches_run_paths_stubs import BATCH, Stop
from batches_run_paths_testing import World, compiled, run

CONCLUDE = "batch reviewed %s" % BATCH


@pytest.fixture(scope="module")
def source(tmp_path_factory):
    return compiled(tmp_path_factory.mktemp("compiled"))


@pytest.fixture(autouse=True)
def one_session(monkeypatch, tmp_path_factory):
    """One session, this process its own, with no transcript of a reviewer's."""
    monkeypatch.delenv(batch_driving.MARK, raising=False)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "one")
    monkeypatch.setenv("CLAUDE_PID", str(os.getpid()))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path_factory.getbasetemp() / "no-transcripts"))


def reviewing(world):
    """The calls from the first review on, a review's conclude by its name."""
    calls = [c.partition(" %s" % BATCH)[0] for c in world.calls]
    return calls[calls.index("review"):]


def entries(world):
    return [json.loads(x) for x in (world.root / "run" / langgraph_log.LOG_FILE).read_text().splitlines()]


def test_a_first_reply_outside_the_findings_form_is_mended_in_its_own_session(source, tmp_path, monkeypatch):
    world, prompts, claude = World(tmp_path, unformed=1), [], World.claude
    monkeypatch.setattr(world, "claude", lambda args, **more: prompts.append(args) or claude(world, args, **more))
    final = run(source, world)
    assert final["outcome"] == "done", final
    assert reviewing(world) == ["review", "batch reviewed", "mend", "batch reviewed"] and world.reviews == 1
    review, mend = [e for e in entries(world) if e["operation"].startswith("reviews.") and "conclude" not in e["operation"]]
    asked, told = prompts[-2:]
    assert asked[asked.index("--session-id") + 1] == told[told.index("--resume") + 1] == review["session"]
    assert mend["session"] == review["session"] and mend["operation"] == "reviews.mend"
    assert "- ## Findings is missing\n" in told[told.index("-p") + 1]
    assert batch_refusals.kept(world.root, batch_refusals.conclude_key(BATCH))["count"] == 0


def test_a_second_reply_outside_the_findings_form_has_the_change_reviewed_afresh(source, tmp_path):
    """Its reply is kept at the brief's findings file, though it follows a conclude, so the next conclude reads it."""
    world = World(tmp_path, unformed=2)
    assert run(source, world)["outcome"] == "done"
    assert reviewing(world) == ["review", "batch reviewed", "mend", "batch reviewed", "review", "batch reviewed"]
    sessions = [e["session"] for e in entries(world) if e["operation"] in ("reviews.review", "reviews.mend")]
    assert len(sessions) == 3 and sessions[0] == sessions[1] != sessions[2]


@pytest.mark.parametrize("how", ["refused", "broken"])
def test_a_mend_that_ends_other_than_done_has_the_change_reviewed_afresh(source, tmp_path, how):
    world = World(tmp_path, unformed=1, stop=Stop("reviews.mend", how))
    final = run(source, world)
    assert final["outcome"] == "done", final
    assert reviewing(world) == ["review", "batch reviewed", "mend", "review", "batch reviewed"]
    assert [r["outcome"] for r in final["runs"] if r["node"] == "reviews.mend"] == ["failed"]
