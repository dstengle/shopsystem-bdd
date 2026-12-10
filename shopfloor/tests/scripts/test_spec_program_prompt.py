"""An agent node's prompt (graph-runner r18, i1383): the runtime writes it of the node's own operation, with each thing
the next request it takes holds and the reply, errors included, of the node run whose routing returned the request,
never the run's inputs as a whole nor what the request holds that is no thing of its operation."""
import spec_program_runtime as rt


def test_the_prompt_names_the_request_s_things_and_the_reply_it_follows_not_the_inputs():
    node = {"operation": "implementers.repair", "invokes": {"plugin agent": "batch-implementer"}}
    request = {"operation": "implementers.repair", "task": "t1", "file": ["a.py"], "lines": ["batches#r320"]}
    because = {"run": "r1", "node": "batches.finish", "outcome": "refused", "reason": "chore breaking",
               "errors": [{"reason": "chore breaking", "names": ["check:make lint"]}], "content": None}
    said = rt.prompt(node, request, because)
    assert said.startswith("Carry out the operation implementers.repair with the task \"t1\", the file [\"a.py\"].")
    assert "batches.finish node run" in said and "check:make lint" in said and "chore breaking" in said
    assert "batches#r320" not in said and "unrelated" not in said


def test_a_prompt_with_no_reply_before_it_names_only_the_request():
    said = rt.prompt({"operation": "reviews.review"}, {"operation": "reviews.review", "batch": "batch-1"}, None)
    assert "the batch \"batch-1\"" in said and "follows" not in said
