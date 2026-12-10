"""The driver's park with an implementer's question (batches r330-r332, i1243, i1246, review-1 f1 of batch-325):
`work batch advance --json --question <task|item> <text>` takes `park item` first and leaves the item `needs-input`
with the question written into it, and the batch workflow passes an implementer's or a corrector's question on to the
advance."""
import json

import backlog_items
from backlog_testing import work
from review_testing import FIX_NOW_B1, findings, ok, published
from test_batch_tasks import resumed, started  # noqa: F401  (the fixture)
from test_batch_workflow import text

QUESTION = "Which of the two step forms does the line mean?"


def advanced(repo, *asked):
    done = ok(work(repo, "batch", "advance", "batch-1", "--json", "--question", *asked))
    return json.loads(done.stdout)["content"]


def parked(repo, step, item):
    park = "park item: shop work batch park batch-1 %s" % item
    assert any(t.startswith(park) for t in step["steps taken"]), step["steps taken"]
    found = backlog_items.find(repo, item)
    assert found.status == "needs-input" and QUESTION in found.question, (found.status, found.question)


def test_an_implementers_question_parks_the_tasks_item(started):  # noqa: F811
    resumed(started)
    parked(started, advanced(started, "t1", QUESTION), "b1")
    assert backlog_items.find(started, "b2").status == "in-batch"


def test_a_correctors_question_parks_the_findings_item(batch_repo):
    published(batch_repo)
    ok(work(batch_repo, "batch", "brief", "batch-1"))
    findings(batch_repo).write_text(FIX_NOW_B1)
    ok(work(batch_repo, "batch", "reviewed", "batch-1"))
    parked(batch_repo, advanced(batch_repo, "b1", QUESTION), "b1")


def test_the_workflow_passes_a_question_to_the_advance():
    source = text()
    assert "work batch advance ${B} --json${asking}" in source and " --question ${task} " in source, (
        "batch.js passes no implementer's question to the advance")
    assert "questions = await build(step)" in source and "questions = await repair(step)" in source
    assert "questions = await fix(step)" in source, "batch.js passes no corrector's question"
