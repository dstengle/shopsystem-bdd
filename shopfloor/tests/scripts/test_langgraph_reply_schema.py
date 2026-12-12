"""A graph's agent node held to the form of its reply by its own run (the LangGraph adapter's r33, r34, i1495, adapter
decision 0016): the reply schema of its operation given as `--json-schema`, none to an agent whose reply is kept at a
findings file; StructuredOutput among the tools of an agent that declares them; its outcome, reason and question read
from the final result's `structured_output` alone; and its prose, off the events before it, kept as `report`."""
import json

import langgraph_lookups as ll
import langgraph_nodes as nodes
import langgraph_prompts as lp
import langgraph_reply as lr
import langgraph_runtime as rt
import pytest
from plumbing import plugin_home

PROSE = "Built the two modules, in abc123."     # a line separator JSON leaves as it is, no end of a line
DONE = {"outcome": "done"}


def said(*blocks, parent=None):
    return {"type": "assistant", "parent_tool_use_id": parent, "message": {"content": list(blocks)}}


def text(words):
    return {"type": "text", "text": words}


def final(**more):
    return {"type": "result", "is_error": False, "result": json.dumps(more.get("structured_output")),
            "total_cost_usd": 0.5, "session_id": "s-1", **more}


@pytest.fixture
def claude(monkeypatch):
    """`claude -p` stood in for, printing the events it is given, a line each: the arguments of each start."""
    started = []

    def prints(*events, err=""):
        out = "".join((e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)) + "\n" for e in events)

        class Process:
            def __init__(self, args, **_):
                started.append(args)

            def communicate(self, timeout=None):
                return out, err
        monkeypatch.setattr(rt.subprocess, "Popen", Process)
        return started
    monkeypatch.setattr(nodes, "PLUGIN", str(plugin_home.HOME))
    return prints


def schema(args):
    return json.loads(args[args.index("--json-schema") + 1])


@pytest.mark.parametrize(("operation", "outcomes"), [
    ("implementers.build", ["done", "refused"]), ("implementers.repair", ["done", "refused"]),
    ("implementers.correct", ["done", "refused"]), ("implementers.look at", ["done", "failed"]),
    ("notes.sort", ["done", "refused", "failed"])])
def test_an_agent_is_prompted_with_the_reply_schema_of_its_operation(claude, operation, outcomes):
    started = claude(final(structured_output=DONE))
    nodes.run_agent("a", "go", operation=operation)
    held = schema(started[0])
    assert held["properties"]["outcome"]["enum"] == outcomes and held["required"] == ["outcome"]
    assert {k: v["type"] for k, v in held["properties"].items()} == dict.fromkeys(("outcome", "reason", "question"),
                                                                                  "string")
    assert held["type"] == "object" and held["additionalProperties"] is False


def test_the_runtime_gives_an_agent_the_schema_of_its_node_s_operation(claude, monkeypatch):
    monkeypatch.setattr(rt, "GRAPH", {"nodes": []})
    started = claude(final(structured_output=DONE))
    rt.once({"operation": "implementers.look at", "invokes": {"plugin agent": "batch-implementer"}}, None, None, {})
    assert schema(started[0])["properties"]["outcome"]["enum"] == ["done", "failed"]


def test_every_agent_prints_its_events_and_a_reviewer_kept_at_a_findings_file_has_no_schema(claude, tmp_path):
    started = claude(said(text("Reading.")), final(result="## Verdict\n"))
    grants = {"allowed tools": ["Read", "Bash(grep:*)"]}
    out = nodes.run_agent("pr-reviewer", "go", keep=str(tmp_path / "f.md"), grants=grants, operation="reviews.review")
    assert (tmp_path / "f.md").read_text() == "## Verdict\n" == out["text"] and out["outcome"] == "done"
    assert "--json-schema" not in started[0] and lr.STRUCTURED not in started[0][started[0].index("--agents") + 1]
    nodes.run_agent("a", "go")
    for args in started:
        assert args[args.index("--output-format") + 1] == "stream-json" and "--verbose" in args


def test_structured_output_is_added_to_the_tools_an_agent_s_definition_declares(claude):
    """claude ignores the schema without a word where the definition's tools leave StructuredOutput out."""
    path = plugin_home.HOME / "agents" / "batch-implementer.md"
    before, started = path.read_text(), claude(final(structured_output=DONE))
    nodes.run_agent("batch-implementer", "go", grants={"allowed tools": ["Read", "Bash(git:*)"]})
    nodes.run_agent("no-such-agent", "go")
    given = json.loads(started[0][started[0].index("--agents") + 1])["batch-implementer"]
    assert given["tools"] == ["Read", "Glob", "Grep", "Bash", "Edit", "Write", "StructuredOutput"]
    assert given["prompt"] == before.split("---\n", 2)[2].strip() and given["model"] == "opus"
    assert "StructuredOutput" not in started[0][started[0].index("--allowedTools"):]
    assert "--agents" not in started[1] and path.read_text() == before


def test_an_agent_is_given_bash_for_its_lookups_and_structured_output_at_once():
    _, words = ll.defined("pr-reviewer", {"allowed tools": ["Bash(grep:*)"]}, str(plugin_home.HOME), [lr.STRUCTURED])
    given = json.loads(words)["pr-reviewer"]
    assert given["tools"] == ["Read", "Glob", "Grep", "Bash", lr.STRUCTURED] and "lookups grep alone" in given["prompt"]


def test_the_outcome_is_the_structured_output_s_and_the_prose_is_kept_as_the_report(claude):
    asked = {"outcome": "refused", "reason": "open question", "question": "Which reading?"}
    claude(said(text("I start.")), said(text(PROSE)), said(text("A subagent's."), parent="u1"),
           said({"type": "tool_use", "name": lr.STRUCTURED, "input": asked}), final(structured_output=asked),
           {"type": "system", "subtype": "late"})
    out = nodes.run_agent("a", "go")
    assert (out["outcome"], out["reason"], out["cost"], out["session"]) == ("refused", "open question", 0.5, "s-1")
    assert out["content"] == {**asked, "report": PROSE} == json.loads(out["text"])


def test_an_agent_that_wrote_no_prose_has_no_report(claude):
    claude(final(structured_output=DONE))
    assert nodes.run_agent("a", "go")["content"] == DONE


def test_a_final_result_with_no_structured_output_is_broken_naming_it_its_prose_kept(claude):
    """Never read off the prose, though it ends with a JSON outcome."""
    prose = 'Built.\n{"outcome": "done"}'
    for more in ({}, {"structured_output": None}, {"structured_output": {"reason": "x"}}):
        claude(said(text(prose)), final(**{"result": prose, **more}))
        out = nodes.run_agent("a", "go")
        assert (out["outcome"], out["cost"]) == ("broken", 0.5) and "structured_output" in out["reason"]
        assert out["content"]["report"] == prose and json.loads(out["text"])["report"] == prose


def test_an_error_stays_broken_and_output_with_no_final_result_names_what_was_printed_beside_its_events(claude):
    claude(said(text(PROSE)), final(is_error=True, result="overloaded", structured_output=DONE))
    out = nodes.run_agent("a", "go")
    assert (out["outcome"], out["reason"], out["content"]) == ("broken", "overloaded", None)
    claude(said(text(PROSE)), "no such option")
    assert nodes.run_agent("a", "go", session="s-2") == {**nodes.reply("broken", "no such option"), "session": "s-2"}
    claude(said(text(PROSE)))
    assert nodes.run_agent("a", "go")["reason"] == "no final result"


def test_the_reply_file_the_route_reads_holds_the_report(claude, monkeypatch, tmp_path):
    claude(said(text(PROSE)), final(structured_output=DONE))
    monkeypatch.setattr(rt, "GRAPH", {"route": {"command": "work batch route"}, "nodes": []})
    monkeypatch.setattr(rt, "run_script", lambda _c, _w: rt.reply("returned", content={}))
    monkeypatch.setitem(rt.FOLDER, "run", str(tmp_path))
    kept = rt.once({"operation": "implementers.build", "invokes": {"plugin agent": "a"}}, None, None, {})
    assert kept["content"] == {**DONE, "report": PROSE} == json.loads((tmp_path / (kept["id"] + ".json")).read_text())


def test_the_prompts_ask_for_the_prose_and_the_outcome_and_for_no_json_in_the_text():
    run = {"batch": "batch-7", "task": "t2", "item": "i9"}
    asked = [nodes.prompt({"operation": o, "grants": None}, run, None) for o in (
        "implementers.build", "implementers.repair", "implementers.correct", "implementers.look at", "notes.sort")]
    assert asked[0].endswith(lp.PROMPT_REPLY) and asked[3].endswith(lp.PROMPT_LOOKED)
    for words in asked:
        end = words[-400:]
        assert "JSON" not in end and "outcome" in end and "reason" in end and "`done`" in end, end
    assert "`open question`" in lp.PROMPT_REPLY and "question" in lp.PROMPT_REPLY and "`failed`" in lp.PROMPT_LOOKED
