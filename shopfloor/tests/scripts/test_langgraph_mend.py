"""A review mended by its own reviewer (review-guarantees r22, i1494): the reviews.mend node of a compiled graph goes on
in the session the run's log keeps of the last review (`claude --resume`), prompted with the slips alone, and its reply
is kept at the findings file of the brief its next request names and returned. Failed with no session to resume, and on
any end but done. A reviewer asked again after a refused conclude is given the same brief and findings file."""
import json

import langgraph_log
import langgraph_nodes as nodes
import langgraph_runtime as rt
import pytest

SLIPPED, MENDED = "It is fine.\n", "## Verdict\n\nFine.\n\n## Findings\n\nNone.\n"
SLIPS = ["## Verdict is missing or empty", "a note: - where: notes.py:64 is not a place the proposed change holds"]
REFUSED = {"node": "reviews.conclude", "outcome": "refused", "content": None}      # the reply either node follows


def node(operation):
    return {"operation": operation, "invokes": {"plugin agent": "pr-reviewer"}, "role": "reviewer"}


@pytest.fixture
def world(monkeypatch, tmp_path):
    """A review folder with a brief and a reply that slips, and a run's log holding its review's session `s-2`."""
    monkeypatch.setattr(nodes, "CONTEXT", str(tmp_path))
    monkeypatch.setitem(langgraph_log.RUN_LOG, "folder", str(tmp_path))
    (tmp_path / "brief.md").write_text("# Review brief\n\nFindings file: %s\n" % (tmp_path / "findings.md"))
    (tmp_path / "findings.md").write_text(SLIPPED)
    (tmp_path / langgraph_log.LOG_FILE).write_text("".join(json.dumps(e) + "\n" for e in (
        {"operation": "reviews.review", "session": "s-1"}, {"operation": "reviews.review", "session": "s-2"},
        {"operation": "reviews.conclude", "session": None})))
    return tmp_path


def claude(monkeypatch, said=MENDED, **result):
    """`claude -p` stood in for, its final result naming no session: the arguments of each start."""
    started = []

    class Process:
        def __init__(self, args, **_):
            started.append(args)

        def communicate(self, timeout=None):
            return json.dumps({"type": "result", "result": said, "total_cost_usd": 0.1, **result}), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    return started


def ran(world, operation, **things):
    request = {"operation": operation, "batch": "batch-1", "review brief": str(world / "brief.md"), **things}
    return rt.runner(node(operation))({"inputs": {"batch": "batch-1"}, "request": request, "because": REFUSED})["last"]


def option(args, name):
    return args[args.index(name) + 1] if name in args else None


@pytest.mark.requirement("review-guarantees#r22")
def test_a_review_mended_keeps_the_next_reply_of_the_same_session(monkeypatch, world):
    started = claude(monkeypatch)
    said = ran(world, "reviews.mend", review=str(world / "findings.md"), slip=SLIPS)
    assert (said["outcome"], said["content"]["reply"]) == ("done", MENDED)
    assert (world / "findings.md").read_text() == MENDED
    [args] = started
    assert (option(args, "--resume"), option(args, "--session-id"), option(args, "--json-schema")) == ("s-2", None, None)
    told = option(args, "-p")
    assert "\n- %s\n- %s\n" % tuple(SLIPS) in told and "brief.md" not in told, told
    last = json.loads((world / langgraph_log.LOG_FILE).read_text().splitlines()[-1])
    assert (last["operation"], last["outcome"], last["session"]) == ("reviews.mend", "done", "s-2")


def test_a_mend_with_no_session_to_resume_fails_and_starts_no_agent(monkeypatch, world):
    started = claude(monkeypatch)
    (world / langgraph_log.LOG_FILE).unlink()
    said = ran(world, "reviews.mend", review="r", slip=SLIPS)
    assert (said["outcome"], said["reason"], started) == ("failed", nodes.UNSESSIONED, [])


@pytest.mark.parametrize("result", [{"is_error": True}, {"said": "  \n"}, {"said": 'No.\n{"outcome": "refused"}'}],
                         ids=["an error", "no reply", "refused"])
def test_a_mend_that_ends_other_than_done_fails(monkeypatch, world, result):
    claude(monkeypatch, **result)
    assert ran(world, "reviews.mend", review="r", slip=SLIPS)["outcome"] == "failed"


def test_a_reviewer_asked_again_is_given_its_brief_and_keeps_its_reply(monkeypatch, world):
    started = claude(monkeypatch)
    said = ran(world, "reviews.review", change="https://x/pull/1")
    assert said["outcome"] == "done" and (world / "findings.md").read_text() == MENDED
    [args] = started
    assert option(args, "-p").startswith(str(world / "brief.md"))
    assert option(args, "--session-id") and not option(args, "--resume") and not option(args, "--json-schema")
