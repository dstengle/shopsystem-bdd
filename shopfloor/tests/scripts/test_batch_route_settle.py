"""batch_route_settle and what a settler's node is given (i1815, i1820, batches r536-r545, r548-r551, r557, r558, r571-r573): every request of its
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


ON_TASK, ON_FINDING = ("r536", "r538", "r540", "r542"), ("r537", "r539", "r541", "r543")


def test_a_settler_s_node_run_takes_the_lines_of_a_finding_or_of_a_task_never_both(run):
    """i1820: both kinds of line leave settlers.settle; the finding the request holds tells them apart."""
    operations = batch_route._operations(plugin_home.PLACE)
    run.asked, run.names = "Which one?", ["answer:The first.", "prior change:Fix x."]
    assert [decide(line, run) for line in ON_FINDING] == [None] * 4 and decide("r545", run) is None
    assert not batch_route_settle.answered(run)
    run.finding = "f3"
    assert decide("r544", run) is None and not batch_route_settle.answered(run)
    assert [decide(line, run) for line in ON_TASK] == [None] * 4
    assert decide("r537", run) == [{
        "operation": "implementers.correct", "batch": "batch-2", "review finding": "f3", "item": "i1",
        "branch": "batch-2-i1", "answer": "The first.", "open question": "Which one?"}]
    for line in ON_FINDING:
        assert batch_route.checked(decide(line, run), operations), line


@pytest.mark.parametrize("finding, lines, others", [
    (None, ("r563", "r564", "r565"), ("r571", "r572", "r573")),
    ("f3", ("r571", "r572", "r573"), ("r563", "r564", "r565"))])
def test_a_settler_that_settles_nothing_parks_the_item_whatever_its_question_is_on(run, finding, lines, others):
    """i1834, i1820, i1842: a settler of a finding's question ends in the same ways, each by its own line, and must not
    end the run either."""
    run.asked, run.finding = "Which one?", finding
    asked = [decide(line, run)[0]["question"] for line in lines]
    assert [decide(line, run) for line in others] == [None] * 3
    assert asked == ["Which one? (%s)" % batch_route_settle.LOOSE, "Which one?", "Which one?"]


def test_two_findings_of_one_item_each_have_their_question_and_answer_kept(run):
    """i1820: corrections run at once, so both may be settled before the task has its first answer."""
    run.finding = "f1"
    assert decide("r557", run)[0]["review finding"] == "f1" and decide("r558", run) is None
    for run.finding, run.asked, answer in (("f1", "Which one?", "The first."), ("f2", "How many?", "Two.")):
        run.names = ["answer:%s" % answer]
        decide("r545", run)
        decide("r545", run)
    notes = backlog_items.find(run.root, "i1").sections["Notes"].splitlines()
    assert [x for x in notes if x.startswith("settled")] == [
        'settled on batch-2 t1: asked "Which one?"; answered "The first."',
        'settled on batch-2 t1: asked "How many?"; answered "Two."']
    assert decide("r557", run) is None and decide("r558", run)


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


def test_a_settler_and_the_correction_after_it_are_prompted_with_the_finding_and_the_question():
    """i1820: the settler reads the finding the question is on, and the correction has the question and its answer; a
    correction no question stopped, and a question on a task, say neither."""
    held = {"batch": "batch-2", "task": "t1", "item": "i1", "branch": "batch-2-i1", "open question": "Which one?"}
    asked = langgraph_nodes.prompt({"operation": SETTLE}, dict(held, **{"review finding": "f3"}), None)
    assert "correcting review finding f3" in asked and "read-findings batch-2 --finding f3" in asked
    assert "review finding" not in langgraph_nodes.prompt({"operation": SETTLE}, held, None)
    correction = {"batch": "batch-2", "item": "i1", "branch": "batch-2-i1", "review finding": "f3", "answer": None}
    said = langgraph_nodes.prompt({"operation": "implementers.correct"}, dict(
        correction, **{"answer": "The first.", "open question": "Which one?"}), {"node": SETTLE, "outcome": "done"})
    assert "finding f3 open" in said and "Question: Which one?" in said and "Answer: The first." in said
    plain = langgraph_nodes.prompt({"operation": "implementers.correct"}, correction, None)
    assert "open question, which is settled" not in plain and "None" not in plain


def test_the_route_is_given_the_question_a_settler_was_asked_and_the_finding_it_is_on(monkeypatch):
    monkeypatch.setattr(langgraph_runtime, "GRAPH", {"route": {
        "options": ["--task", "--finding", "--open-question"], "spells": {"review finding": "--finding"}}})
    words = langgraph_runtime.spelled(SETTLE, {"outcome": "done"}, {
        "operation": SETTLE, "task": "t1", "open question": "Which one?", "batch brief": "/b",
        "review finding": "f3"}, {}, None)
    assert words[-6:] == ["--task", "t1", "--open-question", "Which one?", "--finding", "f3"]
