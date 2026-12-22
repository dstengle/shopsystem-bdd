"""The form of an agent node's reply in a graph `spec compile --target langgraph` writes, held by the agent's own run (the
LangGraph adapter's r33, r34, i1495, adapter decision 0016), embedded in the graph's source before langgraph_nodes' by
langgraph_source, so that it imports no module of the plugin.

An agent is given the reply schema of its operation (`schema_of`, the words `held_to`): its outcome, one of those its
prompt offers, its reason and its question. `claude` then gives the agent the StructuredOutput tool (`STRUCTURED`) and
prints what the agent called it with as the final result's `structured_output`, its `result` that object's text, no
longer the prose; the prose is only in the events printed before it. So an agent prints its events (`EVENTS`), read by
`printed`: its final result, the last event of type `result`, and its report, the last text the agent itself wrote. A settler that
ends with no outcome, or refuses with no reason, is given a refusal with that reason in its place (`given_reason`)."""
import json

EVENTS = ["--output-format", "stream-json", "--verbose"]     # every event a line; -p takes stream-json only with verbose
STRUCTURED = "StructuredOutput"     # the tool the schema is held by: an agent whose tools leave it out is held to none
OUTCOMES = {"implementers.build": ["done", "refused"], "implementers.repair": ["done", "refused"],
            "implementers.correct": ["done", "refused"]}
TEXT = {"type": "string"}
SETTLING = "settlers.settle"
PARTS = {SETTLING: {     # what an operation's reply holds in place of a reason of any text and a question
    "reason": {"type": "string", "enum": ["prior change", "answer for the person to give",
                                          "uncommitted change in a dependent workspace"]},
    "answer": TEXT, "prior_change": TEXT}}
ANY_OUTCOME = ["done", "refused", "failed"]     # of an operation with no template, as langgraph_nodes' `prompt` asks
UNSTRUCTURED = "no structured_output in the final result"
ENDLESS, UNREASONED = "settler ending with no outcome", "refusal with no reason"     # the run's, in a settler's place


def schema_of(operation):
    """The reply schema of `operation`: an outcome its prompt offers, a reason and a question, or the parts the
    operation has of its own (`PARTS`: a settler's reason, answer and prior change, i1815), and nothing else."""
    return {"type": "object", "required": ["outcome"], "additionalProperties": False,
            "properties": {"outcome": {"type": "string", "enum": OUTCOMES.get(operation, ANY_OUTCOME)},
                           **PARTS.get(operation, {"reason": TEXT, "question": TEXT})}}


def held_to(operation):
    """The words that hold an agent's reply to the schema of `operation`."""
    return ["--json-schema", json.dumps(schema_of(operation))]


def printed(out):
    """(final result, report, rest) of what `claude` printed, an event a line: the last event of type `result`, None
    where there is none; the last text the agent itself wrote, never a subagent's, None where it wrote none; and the
    lines that are no event, as an error it printed."""
    events, rest = [], []
    for line in out.split("\n"):     # never splitlines: JSON leaves U+2028 as it is within a text
        try:
            event = json.loads(line)
        except ValueError:
            event = None
        if isinstance(event, dict):
            events.append(event)
        else:
            rest.append(line)
    finals = [e for e in events if e.get("type") == "result"]
    texts = [t for e in events if e.get("type") == "assistant" and not e.get("parent_tool_use_id") for t in texts_of(e)]
    return finals[-1] if finals else None, texts[-1] if texts else None, "\n".join(rest).strip()


def texts_of(event):
    """The texts an assistant event holds."""
    content = (event.get("message") or {}).get("content")
    return [b["text"] for b in content if isinstance(b, dict) and b.get("type") == "text"
            and str(b.get("text") or "").strip()] if isinstance(content, list) else []


def structured(result, report):
    """What an agent's final result says, {outcome, reason, question} as its `structured_output` gives them with its
    `report` where it wrote one; the outcome broken, the reason naming what is missing, where it gives no outcome: the
    prose is never searched for one."""
    said = result.get("structured_output")
    if not isinstance(said, dict) or not said.get("outcome"):
        said = {"outcome": "broken", "reason": UNSTRUCTURED}
    return {**said, "report": report} if report else said


def given_reason(operation, said):
    """The reply `said` of a node run of `operation`: a settler's that ends with no outcome (broken, timed out), or
    that refuses with no reason, given in its place as a refusal with the reason that says so (batches r564, r565,
    i1834), so that its item is parked and the run goes on, what it ended with kept as its report where it wrote
    none; its cost and figures its own. Any other reply is as it is."""
    if operation != SETTLING or said["outcome"] in ("done", "failed") or (
            said["outcome"] == "refused" and str(said["reason"] or "").strip()):
        return said
    held = said["content"] if isinstance(said["content"], dict) else {}
    held = {"report": str(said["reason"] or "none"), **held, "outcome": "refused",
            "reason": UNREASONED if said["outcome"] == "refused" else ENDLESS}
    return {**said, "outcome": "refused", "reason": held["reason"], "content": held, "text": json.dumps(held)}
