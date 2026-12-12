"""A graph's agent node run after the node that wrote a review brief (review-guarantees r15, i1288): the reply of
the agent, `pr-reviewer` run headless as `claude -p`, kept byte for byte at the findings file the brief names, so
that `work batch reviewed` reads it there, and returned as the node run's content; an agent run after any other
node keeps nothing."""
import json

import langgraph_nodes as nodes
import langgraph_runtime as rt
import pytest

REPLY = "## Verdict\n\nThe reviewer's verdict.\n\n## Findings\n\nNone.\n"


def _claude(monkeypatch, said, **structured):
    """`claude -p` stood in for: its final result's `result` is `said`, its `structured_output` the rest, if any."""
    class Process:
        def __init__(self, args, **_):
            pass

        def communicate(self, timeout=None):
            return json.dumps({"type": "result", "result": said, "total_cost_usd": 0.5,
                               **({"structured_output": structured} if structured else {})}), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)


def _briefed(tmp_path, monkeypatch):
    """A review brief in the context folder `tmp_path` naming its findings file, and the state the review's node run
    is sent with: the reply it follows, the brief's node run's, its content the brief's path, as `work batch brief
    --json` prints it."""
    monkeypatch.setattr(nodes, "CONTEXT", str(tmp_path))
    folder = tmp_path / "scratch" / "batch-1-review-1"
    folder.mkdir(parents=True)
    findings = folder / "findings.md"
    (folder / "brief.md").write_text("# Review brief\n\nBatch: batch-1\nHead: abc\nFindings file: %s\n" % findings)
    last = {"operation": "batches.brief", "outcome": "done", "reason": None,
            "content": "removed an old brief.md\n%s\n" % (folder / "brief.md"), "takes": None}
    return findings, {"inputs": {"batch": "batch-1"}, "because": last}


def _node():
    return {"operation": "reviews.review", "invokes": {"plugin agent": "pr-reviewer"}, "grants": None}


@pytest.mark.requirement("review-guarantees#r15")
def test_the_reviewer_s_reply_is_kept_at_the_findings_file_its_brief_names(monkeypatch, tmp_path):
    findings, state = _briefed(tmp_path, monkeypatch)
    _claude(monkeypatch, REPLY)
    out = rt.runner(_node())(state)
    assert findings.read_text() == REPLY
    assert out["last"]["outcome"] == "done"
    assert out["last"]["content"]["reply"] == REPLY
    assert out["last"]["content"]["findings file"] == str(findings)


def test_a_json_outcome_the_reply_ends_with_is_not_kept_in_the_findings_file(monkeypatch, tmp_path):
    findings, state = _briefed(tmp_path, monkeypatch)
    _claude(monkeypatch, REPLY + '\n{"outcome": "done"}\n')
    out = rt.runner(_node())(state)
    assert findings.read_text() == REPLY
    assert out["last"]["outcome"] == "done"


def test_an_empty_reply_keeps_no_findings_file_and_is_broken(monkeypatch, tmp_path):
    findings, state = _briefed(tmp_path, monkeypatch)
    _claude(monkeypatch, "  \n")
    out = rt.runner(_node())(state)
    assert not findings.exists()
    assert out["last"]["outcome"] == "broken"


def test_an_agent_run_after_a_node_that_wrote_no_review_brief_keeps_nothing(monkeypatch, tmp_path):
    monkeypatch.setattr(nodes, "CONTEXT", str(tmp_path))
    (tmp_path / "brief.md").write_text("# Batch brief\n\nThe findings file it names.\n")
    _claude(monkeypatch, '{"outcome": "done"}', outcome="done")
    state = {"because": {"node": "batches.resume", "outcome": "done", "content": str(tmp_path / "brief.md")}}
    out = rt.runner({"operation": "implementers.build", "invokes": {"plugin agent": "batch-implementer"}})(state)
    assert out["last"]["outcome"] == "done" and "reply" not in out["last"]["content"]
    assert sorted(p.name for p in tmp_path.iterdir()) == ["brief.md"]


def test_an_agent_s_reply_reaches_the_routing_as_the_json_of_its_structured_output(monkeypatch, tmp_path):
    monkeypatch.setattr(nodes, "CONTEXT", str(tmp_path))
    said = {"outcome": "refused", "reason": "open question", "question": "Which reading is meant?"}
    _claude(monkeypatch, json.dumps(said), **said)
    out = nodes.run_agent("batch-implementer", "Build t1.")
    assert json.loads(out["text"]) == said
    assert (out["outcome"], out["reason"]) == ("refused", "open question")
