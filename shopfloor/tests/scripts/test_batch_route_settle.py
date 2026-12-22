"""batch_route_settle and what a settler's node is given (i1815, batches r536-r544, r548-r551): every request of its
decisions holding what its operation takes in the domain model, a task's answer its own batch's alone, a question or an
answer of several lines kept as one, a settler's reply read (with its report where it names no answer), its reply schema
and prompt, the prompt of the repair that follows it, and the question handed to the route command."""
import json

import backlog_items
import batch_amend
import batch_git
import batch_route
import batch_route_build
import batch_route_settle
import langgraph_nodes
import langgraph_prompts
import langgraph_reply
import langgraph_runtime
import pytest
from backlog_testing import git, item_text
from batch_plan import Batch, Task
from plumbing import layout, plugin_home

SETTLE = "settlers.settle"


@pytest.fixture
def run(tmp_path, monkeypatch):
    """A node run of task t1 of batch-2 in a repository holding its item, i1."""
    git(tmp_path, "init", "-q", "-b", "main")
    for key, value in (("user.name", "T"), ("user.email", "t@example.com"), ("commit.gpgsign", "false")):
        git(tmp_path, "config", key, value)
    backlog = layout.located(tmp_path).backlog
    backlog.mkdir(parents=True)
    (backlog / "i1.md").write_text(item_text("i1", title="Item i1", status="in-batch"))
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "the backlog")
    monkeypatch.setattr(batch_route_build.Run, "kept_change", lambda self, branch=None: "abc1234")
    batch = Batch("batch-2", "batch/x/batch-2", "building", "main", "abc", "batch-2", None,
                  [Task("t1", "i1", "running", "batch-2-i1")])
    return batch_route_build.Run(tmp_path, batch, batch.tasks[0], names=["question:Which\none?"])


def decide(line, run):
    return next(d for d in batch_route_build.DECISIONS if d.line == "batches#%s" % line).decide(run)


def test_every_request_holds_what_its_operation_takes(run):
    operations = batch_route._operations(plugin_home.PLACE)
    assert operations[SETTLE] == ["open question"]
    for line in ("r548", "r549"):
        assert batch_route.checked(decide(line, run), operations)
    assert decide("r550", run) is None and decide("r551", run) is None
    run.asked, run.names = "Which one?", ["answer:The first."]
    for line in ("r536", "r538", "r540", "r542"):
        assert batch_route.checked(decide(line, run), operations), line


def test_a_question_settled_is_kept_once_in_one_line_and_is_its_own_batch_s(run):
    run.asked, run.names = "Which\none?", ["answer:The\n\nfirst."]
    assert not batch_route_settle.answered(run)
    for _ in range(2):
        assert decide("r544", run) is None
    notes = backlog_items.find(run.root, "i1").sections["Notes"].splitlines()
    assert [x for x in notes if x.startswith("settled")] == [
        'settled on batch-2 t1: asked "Which one?"; answered "The first."']
    assert batch_git.git(run.root, "status", "--porcelain").stdout == ""
    assert batch_route_settle.answered(run) and decide("r548", run) is None and decide("r550", run)
    run.batch.name = "batch-20"      # built again in a later batch: its task has no answer there
    assert not batch_route_settle.answered(run)


def test_a_settler_s_reply_read(run, tmp_path):
    reply = tmp_path / "reply.json"
    reply.write_text(json.dumps({"outcome": "refused", "reason": "prior change", "prior_change": "Fix x."}))
    assert batch_route.reply(str(reply))[:2] == (["prior change"], ["prior change:Fix x."])
    reply.write_text(json.dumps({"outcome": "done", "report": "It is\nthe first."}))
    _, run.names, run.text = batch_route.reply(str(reply))
    assert batch_route_settle.said(run, "answer") == "It is the first."


def test_a_settler_is_held_to_its_own_reply_and_asked_for_it():
    held = langgraph_reply.schema_of(SETTLE)["properties"]
    assert held["reason"]["enum"] == [batch_route_settle.CHANGE, batch_route_settle.PERSON, batch_route_settle.LOOSE]
    assert batch_route_settle.LOOSE == batch_amend.LOOSE and batch_amend.LOOSE in langgraph_prompts.PROMPT_SETTLER
    assert sorted(held) == ["answer", "outcome", "prior_change", "reason"]
    said = langgraph_nodes.prompt({"operation": SETTLE}, {
        "operation": SETTLE, "batch": "batch-2", "task": "t1", "item": "i1", "branch": "batch-2-i1",
        "open question": "Which one?", "batch brief": "/b/brief.md"}, None)
    assert "Which one?" in said and "batch amend i1" in said and "/b/brief.md" in said
    assert said.endswith(langgraph_prompts.PROMPT_SETTLER) and "`open question`" not in said


def test_the_repair_after_a_settler_is_prompted_with_the_question_and_its_answer():
    said = langgraph_nodes.prompt({"operation": "implementers.repair"}, {
        "batch": "batch-2", "task": "t1", "item": "i1", "branch": "batch-2-i1", "open question": "Which one?",
        "answer": "The first.", "batch brief": "/b/brief.md"}, {"node": SETTLE, "outcome": "done"})
    assert "Question: Which one?" in said and "Answer: The first." in said and "/b/brief.md" in said
    assert "refused it" not in said and said.endswith(langgraph_prompts.PROMPT_REPLY)


def test_the_route_is_given_the_question_a_settler_was_asked(monkeypatch):
    monkeypatch.setattr(langgraph_runtime, "GRAPH", {"route": {"options": ["--task", "--open-question"]}})
    words = langgraph_runtime.spelled(SETTLE, {"outcome": "done"}, {
        "operation": SETTLE, "task": "t1", "open question": "Which one?", "batch brief": "/b"}, {}, None)
    assert words[-4:] == ["--task", "t1", "--open-question", "Which one?"]
