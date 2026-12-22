"""The runtime of a graph `spec compile --target langgraph` writes (decision 0193, i1383), embedded in the graph's
source by langgraph_source so that the graph runs alone, with LangGraph and the standard library: it imports no
module of the plugin and names no path of its own, taking the graph as data from the constant the graph sets
after it (`GRAPH`); what runs a node is langgraph_nodes' and the run's log langgraph_log's, embedded before it.

The graph is wiring only: it decides nothing a requirement line says. A node per operation runs what its binding
invokes with the things of the next request it takes (`runner`): a script command as the CLI adapter runs it, a plugin
agent headless, the agent, agent model and agent effort the settings file gives its node as the node run starts, which
its node run keeps (`chosen`, graph-runner r30-r38, i1459), the entry node nothing. A node run sent a next request runs its task's chain in the same LangGraph node
run, each next node run its routing returns naming a thing beyond the run's own starting as soon as its own returns,
never at the end of LangGraph's step (`chained`, `joined`, r23, i1416). Each node run is then kept in the
run's log (`log_node_run`, the adapter's r26-r32, i1471) and routed (graph-runner r19):
its reply written to the run folder (`FOLDER`, `<run>.json`) and the route command of the graph's service
(`GRAPH["route"]`, `work batch route` of the batches service) called with the run's things, the node it ran, its
outcome, its reply and the things its request holds that the route takes (`routed`). One conditional edge per node reads
what the routing returned (`router`): a next request naming a thing beyond the run's own a Send of its operation's node
with the request and the reply it follows, which that node run takes (r18); one naming only the run's things a plain
edge to its node, so that LangGraph runs it once however many node runs return it; the exit node the routing returns a
Send of the exit, which sets the run's outcome (r21). The route's refusal refuses the run with its reasons and names and
the node runs that already ran, the outcome and cost of each (r8); a script command's `bad usage` fails the run as
broken, never routed (decision 0115); a run whose request lacks a thing its entry operation takes is refused before any
node runs, naming the operation and the thing (`requested`, r20); a run whose node runs all end with no exit is refused,
naming each node run with no next request (`ended`, r22). A node run is run and logged by `ran_alone`, which
langgraph_alone runs one graph node alone with (r39)."""
import os
import subprocess  # noqa: F401 (run_agent's, which this module hands on)
import uuid
from concurrent.futures import ThreadPoolExecutor

from langgraph_log import begun, log_node_run
from langgraph_nodes import (
    UNSPELLED,
    arguments,
    chosen,
    findings,
    mended,
    prompt,
    reply,
    run_agent,
    run_script,
)
from langgraph_reply import given_reason

START, END, EXIT = "__start__", "__end__", "exit"     # LangGraph's own names of a graph's start and end; the exit's
GRAPH = {}     # the graph sets it, and langgraph_nodes' constants, after this source
FOLDER = {"run": "."}     # the run folder the replies are written to, set by the graph's main
UNNAMED = "shared referent the request does not name"
NO_EXIT = "run ending with no exit"
BAD_USAGE = "bad usage"
UNROUTED = "node run the route command does not route"


class Refusal(Exception):
    """A run's request refused: its reason and the names it names, and, refused at a node, the node runs that already
    ran, each with its outcome and cost, their trace and their cost (`spent`, r8)."""
    outcome = "refused"

    def __init__(self, reason, names, spent=None):
        super().__init__("%s: %s" % (reason, ", ".join(str(n) for n in names)))
        self.reason, self.names = reason, names
        self.spent = {} if spent is None else {k: spent.get(k, d) for k, d in (("runs", []), ("trace", []),
                                                                              ("cost", 0.0))}


class Broken(Refusal):
    """A run failed as broken where a provider cannot answer what the adapter asks (decision 0115), never refused."""
    outcome = "broken"


def requested(inputs):
    """Refused naming the entry operation and each thing it takes that the run's request (`inputs`) does not name
    (graph-runner r20), before any node runs."""
    missing = [p["name"] for p in GRAPH.get("takes") or [] if inputs.get(p["name"]) in (None, "", [])]
    if missing:
        raise Refusal(UNNAMED, [GRAPH["entry"]] + missing)


def own(request, inputs):
    """Whether a next request names only the things of the run's own request."""
    return all(k in inputs and inputs[k] == v for k, v in request.items() if k not in UNSPELLED)


def spelled(operation, said, request, inputs, path):
    """The route command's words for a node run of `operation`: the run's things as the route's parameters spell them,
    the node it ran, its outcome, its reply's file, and each thing its request holds that the route takes an option of
    (`--task`, `--item`, `--finding`), spelled with the option the route data gives the thing's name (`spells`, a
    `review finding` its `--finding`, i1390), else `--<name>`, its spaces hyphens (`--open-question`, i1815)."""
    route = GRAPH["route"]
    words, by = [], "--from"
    for p in sorted((p for p in route.get("parameters") or [] if p.get("positional") is not None),
                    key=lambda p: p["positional"]):
        if inputs.get(p["name"]) is not None:
            words.append(str(inputs[p["name"]]))
    for p in route.get("parameters") or []:
        if p.get("option") and p["name"] not in inputs:
            by = p["option"]
    words += [by, operation]
    words += ["--outcome", said["outcome"]] if said.get("outcome") else []
    words += ["--reply", path] if path else []
    for k, v in (request or {}).items():
        option = (route.get("spells") or {}).get(k) or "--%s" % k.replace(" ", "-")
        if k not in UNSPELLED and k not in inputs and option in (route.get("options") or []):
            words += [option, str(v)]
    return words


def routed(operation, said, request, inputs, run):
    """{requests, ends} the route command returns for the node run `run` of `operation` (graph-runner r19), its reply
    written to `<run folder>/<run>.json`; {refused: {outcome, reason, names}} when the route refuses it, with its
    reasons and names, or does not answer."""
    if not GRAPH.get("route"):
        return {"refused": {"outcome": "broken", "reason": UNROUTED, "names": [operation]}}
    path = None
    if said.get("text") is not None:
        path = os.path.join(FOLDER["run"], "%s.json" % run)
        with open(path, "w", encoding="utf-8") as f:
            f.write(said["text"])
    got = run_script(GRAPH["route"]["command"], spelled(operation, said, request, inputs, path))
    content = got.get("content") if isinstance(got.get("content"), dict) else {}
    if got["outcome"] == "returned":
        return {"requests": content.get("requests") or [], "ends": content.get("ends")}
    errors = got.get("errors") or []
    return {"refused": {"outcome": "refused" if got["outcome"] == "refused" else "broken",
                        "reason": "; ".join(str(e.get("reason")) for e in errors) or got.get("reason") or UNROUTED,
                        "names": [n for e in errors for n in e.get("names") or []] or [operation]}}


def ran_alone(node, request, because):
    """(its id, its arguments, {agent, model, effort} it ran with, its reply) of a node run of `node` taking `request`,
    its binding run with the request's things and the reply it follows (`because`), logged; never routed."""
    start = begun()
    bound = node.get("invokes") or {}
    words, ran = arguments(node, request), {"agent": None, "model": None, "effort": None}
    if "script command" in bound:
        said = run_script(bound["script command"], words)
    elif "plugin agent" in bound:
        ran = chosen(node)
        said = mended(node, request, ran) if node["operation"] == "reviews.mend" else run_agent(
            ran["agent"], prompt(node, request, because), grants=node.get("grants"), keep=findings(because, request),
            model=ran["model"], effort=ran["effort"], session=str(uuid.uuid4()), operation=node["operation"])
        said = given_reason(node["operation"], said)
    else:
        said = reply(None)
    ident = "%s-%s" % (node["operation"], uuid.uuid4().hex[:8])
    log_node_run(ident, node["operation"], request, said, start)
    return ident, words, ran, said


def kept_run(ident, node, request, because, words, ran, said):
    """A node run as the run keeps it: its node, request, the run it follows, arguments, what it ran with and its
    reply."""
    return {"id": ident, "node": node["operation"], "request": request, "follows": (because or {}).get("run"),
            "arguments": list(words), **ran, **{k: said[k] for k in ("outcome", "reason", "errors", "content", "cost")}}


def unusable(node, said):
    """The broken way of a node run whose script command's usage was bad (decision 0115), never routed; else None."""
    if said["outcome"] == "refused" and said["reason"] == BAD_USAGE:
        return {"refused": {"outcome": "broken", "reason": BAD_USAGE, "names": [node["operation"]]
                            + [n for e in said["errors"] for n in e.get("names") or []]}}
    return None


def once(node, request, because, inputs):
    """One node run of `node`, taking the next request `request` (else the run's own), run (`ran_alone`), then
    routed: the node run kept."""
    request = request or {"operation": node["operation"], **inputs}
    ident, words, ran, said = ran_alone(node, request, because)
    way = unusable(node, said) or routed(node["operation"], said, request, inputs, ident)
    return {**kept_run(ident, node, request, because, words, ran, said),
            "requests": way.get("requests") or [], "ends": way.get("ends"), "refused": way.get("refused")}


def followed(last):
    """The reply a next request of the node run `last` follows: the run, its node, outcome, reason, errors and
    content."""
    return {"run": last["id"], "node": last["node"], **{k: last.get(k) for k in ("outcome", "reason", "errors",
                                                                                   "content")}}


def chained(node, request, because, inputs):
    """The node runs of a task's chain (r23): the node run of `node` taking the next request it was sent, then at once,
    in this same LangGraph node run, each next request its routing returns naming a thing beyond the run's own, with
    the reply it follows, side by side when there are several; so a task's next node run starts as soon as its own
    node run returns, never at the end of LangGraph's step while another task's node run still runs. A refused node
    run ends its chain."""
    kept = once(node, request, because, inputs)
    after = [r for r in kept["requests"] if not own(r, inputs)]
    if kept.get("refused") or not after:
        return [kept]
    nodes = {n["operation"]: n for n in GRAPH["nodes"]}
    with ThreadPoolExecutor(len(after)) as pool:
        tails = list(pool.map(lambda r: chained(nodes[r["operation"]], r, followed(kept), inputs), after))
    return [kept] + [k for tail in tails for k in tail]


def joined(runs, inputs):
    """What a chain's edges read, as its last node run: the first refused one, else the one that returned an exit node
    (else its last), with the next requests naming only the run's things that its node runs returned."""
    refused = [r for r in runs if r.get("refused")]
    if refused:
        return refused[0]
    tail = ([r for r in runs if r.get("ends")] or runs[-1:])[0]
    return {**tail, "requests": [r for k in runs for r in k["requests"] if own(r, inputs)]}


def runner(node):
    """The node's function: a node run sent a next request (a Send's) runs its task's chain (`chained`, r23), one
    entered by a plain edge, the run's own request, its one node run (`once`); each kept among the state's runs, and
    what the edges read as its last."""
    def run(state):
        inputs = state.get("inputs") or {}
        if state.get("request"):
            runs = chained(node, state["request"], state.get("because"), inputs)
            last = joined(runs, inputs)
        else:
            runs = [once(node, None, state.get("because"), inputs)]
            last = runs[0]
        return {"last": last, "runs": runs, "cost": sum(r["cost"] or 0.0 for r in runs),
                "trace": [[r["node"], r["outcome"], r["reason"]] for r in runs]}
    return run


def router(operation):
    """The edges out of the operation's node, of what its node run's routing returned: a Send of the node of each
    next request naming a thing beyond the run's own, with the request and the reply it follows (r18); the node of
    each one naming only the run's things, once; a Send of the exit for the exit node returned (r21); the end when
    none. The route's refusal refuses the run, the node runs that already ran with it (r8)."""
    def route(state):
        from langgraph.types import Send
        last, inputs = state.get("last") or {}, state.get("inputs") or {}
        refused = last.get("refused")
        if refused:
            raise (Broken if refused["outcome"] == "broken" else Refusal)(refused["reason"], refused["names"], state)
        because = {"run": last["id"], "node": operation,
                   **{k: last.get(k) for k in ("outcome", "reason", "errors", "content")}}
        out = [Send(EXIT, {"ends": last["ends"], "follows": last["id"]})] if last.get("ends") else []
        for r in last.get("requests") or []:
            if own(r, inputs):
                out += [] if r["operation"] in out else [r["operation"]]
            else:
                out.append(Send(r["operation"], {"inputs": inputs, "request": r, "because": because}))
        return out or [END]
    return route


def exited(state):
    """The exit node: the run's outcome, and its reason, of the exit node the routing returned (r21)."""
    ends = state.get("ends") or {}
    return {"outcome": ends.get("outcome"), "reason": ends.get("reason"), "exits": [state.get("follows")]}


def ended(final):
    """The run's final state, refused naming each node run with no next request and the `run ending with no exit`
    reason when no node run's routing returned an exit node (r22)."""
    if final.get("outcome") is None:
        last = [r["node"] for r in final.get("runs") or [] if not r.get("requests") and not r.get("ends")]
        raise Refusal(NO_EXIT, last, final)
    return final


def build():
    """The LangGraph state graph of the graph, compiled: entered at its entry node."""
    import operator
    from typing import Annotated, TypedDict

    from langgraph.graph import StateGraph

    class State(TypedDict, total=False):     # request and because are a Send's own, never the run's
        inputs: dict
        request: dict
        because: dict
        ends: dict
        follows: str
        last: Annotated[dict, lambda _held, said: said]
        cost: Annotated[float, operator.add]
        trace: Annotated[list, operator.add]
        runs: Annotated[list, operator.add]
        exits: Annotated[list, operator.add]
        outcome: str
        reason: str
    graph = StateGraph(State)
    for node in GRAPH["nodes"]:
        graph.add_node(node["operation"], runner(node))
    graph.add_node(EXIT, exited)
    graph.add_edge(START, GRAPH["entry"])
    graph.add_edge(EXIT, END)
    for node in GRAPH["nodes"]:
        graph.add_conditional_edges(node["operation"], router(node["operation"]))
    return graph.compile()
