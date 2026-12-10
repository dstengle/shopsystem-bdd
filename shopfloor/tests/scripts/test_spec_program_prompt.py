"""An agent node's prompt (graph-runner r18, i1383): the runtime writes it of the node's own operation, with each thing
the next request it takes holds and the reply, errors included, of the node run whose routing returned the request,
never the run's inputs as a whole nor what the request holds that is no thing of its operation."""
import spec_program_runtime as rt
import spec_program_runtime_nodes as nodes


def test_the_prompt_names_the_request_s_things_and_the_reply_it_follows_not_the_inputs():
    node = {"operation": "measurement.conduct", "invokes": {"plugin agent": "batch-implementer"}}
    request = {"operation": "measurement.conduct", "task": "t1", "file": ["a.py"], "lines": ["batches#r320"]}
    because = {"run": "r1", "node": "batches.finish", "outcome": "refused", "reason": "chore breaking",
               "errors": [{"reason": "chore breaking", "names": ["check:make lint"]}], "content": None}
    said = rt.prompt(node, request, because)
    assert said.startswith("Carry out the operation measurement.conduct with the task \"t1\", the file [\"a.py\"].")
    assert "batches.finish node run" in said and "check:make lint" in said and "chore breaking" in said
    assert "batches#r320" not in said and "unrelated" not in said


def test_a_prompt_with_no_reply_before_it_names_only_the_request():
    said = rt.prompt({"operation": "reviews.review"}, {"operation": "reviews.review", "batch": "batch-1"}, None)
    assert "the batch \"batch-1\"" in said and "follows" not in said


def test_an_agent_operation_with_a_template_is_prompted_from_it_with_the_live_directives(monkeypatch):
    """i1388: implementers.build asked as the batch workflow asks it, the directives `work directives --hook` prints."""
    calls = []

    def said(command, words):
        calls.append((command, words))
        return nodes.reply("done", content="The person's live directives: ...\n- directive-1 (quote-1): go on\n7 live")
    monkeypatch.setattr(nodes, "run_script", said)
    monkeypatch.setattr(nodes, "DIRECTIVES", {})
    monkeypatch.setattr(nodes, "PROGRAMS", {"work": "/p/scripts/work"})
    request = {"operation": "implementers.build", "batch": "batch-1", "task": "t1", "item": "i1", "branch": "batch-1-i1",
               "batch brief": "/b/brief.md"}
    text = nodes.prompt({"operation": "implementers.build"}, request, None)
    assert text.startswith("You build task t1 of batch-1: item i1, branch batch-1-i1. Your brief is the batch brief at "
                           "/b/brief.md")
    assert "`python3 /p/scripts/shop work batch resume batch-1`" in text and "- directive-1 (quote-1): go on" in text
    assert "7 live" not in text and '"reason": "open question"' in text and calls == [("work directives", ["--hook"])]
    nodes.prompt({"operation": "implementers.build"}, request, None)
    assert len(calls) == 1


def test_a_review_is_prompted_with_its_brief_s_path_alone(monkeypatch, tmp_path):
    brief = tmp_path / "brief.md"
    brief.write_text("Findings file: f.md\n")
    monkeypatch.setattr(nodes, "CONTEXT", str(tmp_path))
    because = {"node": "batches.brief", "outcome": "done", "content": "written\nbrief.md\n"}
    assert nodes.prompt({"operation": "reviews.review"}, {"batch": "batch-1"}, because) == str(brief)
