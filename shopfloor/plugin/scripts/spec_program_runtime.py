"""The runtime of a program `spec compile --target langgraph` writes (graphs r27-r35, i1244), embedded in the program's
source by spec_program_source so that the program runs alone, with LangGraph and the standard library: it imports no
module of the plugin and names no path of its own, taking the program as data from the constant the program sets
after it (`PROGRAM`); what runs a node is spec_program_runtime_nodes', what a fan-out ranges over
spec_program_runtime_fans', how a condition compares values (`cmp`, `cmp2`) spec_program_runtime_compare's, embedded
before it.

A node runs what its binding invokes: a script command as the CLI adapter runs it (`<program> <words> --json`, the
outcome read off the envelope, never off the exit), or a plugin agent headless (`claude -p` isolated with `--setting-
sources ""`, the agent applied with `--plugin-dir` and `--agent`, with the `--permission-mode` and the `--allowedTools`
its node grants, its outcome read from the JSON reply its final result ends with, as exit 0 and success do not show the
work done; stopped by SIGTERM on its timeout, its cost read from the result). A node's edges are taken on its outcome
and refusal reason, each only while its condition, the logical form of its line's While clause, holds of the objects the
read bindings return (`holds`), a referent its trigger names too bound to the object the run's request names (`seeded`),
one it inherits to the read object the node run it leaves took (spec_program_runtime_inherits', graph-runner r14), never
to any object of its kind; a run whose request names no object of a shared referent's kind is refused before any node
runs (`requested`, r44), and a node's reply no transition leaving it takes refuses the run, naming the node and the
outcome, and keeps the node runs that already ran (as does one whose transitions taken by its outcome all have
conditions that do not hold, graph-runner r13), the outcome and cost of each, in its refusal (`router`, `Refusal`, r57),
as does a fan-out whose trigger referent the request does not name (r58) or that holds no read object (r59), with its
node runs too (graph-runner r9, r10, i1295). What the read bindings return is spec_program_runtime_reads': read with the
things the run's request names that each one's operation takes, the read objects at each one's reply path, a read the
shop refuses or a read object without a model attribute its binding supplies failing the run as broken (`Broken`, the
LangGraph adapter's r9-r13, i1320, i1334)."""
import subprocess  # noqa: F401 (run_agent's, which this module hands on)

from spec_program_runtime_compare import compared, compared2, value
from spec_program_runtime_fans import EMPTY, UNASKED, called, send, triggered, unasked
from spec_program_runtime_inherits import inherited
from spec_program_runtime_nodes import (
    arguments,
    asked,
    findings,
    ident,
    prompt,
    reply,
    run_agent,
    run_script,
)
from spec_program_runtime_reads import (
    LACKING,
    REFUSED,
    at,
    lacking,
    read,
    referents,
    unread,
)

START, END = "__start__", "__end__"     # LangGraph's own names of a graph's start and end
PROGRAM = {}     # the program sets it, and spec_program_runtime_nodes' constants, after this source


def runner(node):
    """The node's function: one node run, its binding run with the arguments of the read object it takes (a fan-out's
    or a forwarding transition's, `takes`), else the run's for its operation; kept as the state's last, its run and
    its node's reply, which an agent prompt holding it gives the agent (r55)."""
    def run(state):
        bound, takes = node.get("invokes") or {}, state.get("takes")
        words = (arguments(node, takes["kind"], takes["object"]) if takes
                 else state.get("arguments", {}).get(node["operation"], []))
        question, words = asked(node, state, words)     # the reason of the node run it is reached from (r11)
        if "script command" in bound:
            said = run_script(bound["script command"], words)
        elif "plugin agent" in bound:
            said = run_agent(bound["plugin agent"], prompt(node, state), grants=node.get("grants"),
                             keep=findings(state))
        else:
            said = reply(None)
        kept = {"node": node["operation"], "takes": takes, "question": question, "arguments": list(words),
                "outcome": said["outcome"], "reason": said["reason"], "cost": said["cost"]}
        return {"last": {"operation": node["operation"], **said, "takes": takes}, "cost": said["cost"],
                "trace": [[node["operation"], said["outcome"], said["reason"]]], "runs": [kept],
                "replies": {node["operation"]: {k: said[k] for k in ("outcome", "reason", "content")}}}
    return run


def objects(inputs=None, spent=None):
    """{kind: [object]} of every read binding, read with the things the run's request names that its operation takes
    (r11, r12): the read objects at its reply path in its command's reply (r9); the run broken naming the read binding
    (`reads.<kind>`) and the error when the shop refuses its command (r13), and the read object and the model
    attribute when a read object lacks one the binding supplies (r10)."""
    out = {}
    for kind, binding in PROGRAM["reads"].items():
        said = read(binding, referents(binding, inputs or {}))
        error = unread(said)
        if error is not None:
            raise Broken(REFUSED, ["reads.%s" % kind, error], spent)
        out[kind] = at(said["content"], binding.get("reply path"))
        missing = lacking(binding, out[kind])
        if missing:
            raise Broken(LACKING, ["reads.%s" % kind, *missing], spent)
    return out


def matches(held, other):
    held = held if isinstance(held, list) else [held]
    return any(ident(h) == ident(other) for h in held)


def related(args, env):
    """Whether a state verb's relation holds: its subject's relation phrase holds the thing of the other role its
    frame names, its object or its preposition's (`<kept change> conflicts with <kept change>`, i1336)."""
    roles = {r[0]: r[1] for r in args[2] if len(r) == 2}
    other = roles.get("object", next((v for k, v in roles.items() if k != "subject"), None))
    subject = env.get((roles.get("subject") or {}).get("ref")) or {}
    phrase = PROGRAM["relations"].get(args[0], args[0])
    return other is not None and matches(subject.get(phrase, []), value(other, env))


def atom(a, env):
    pred, args = a["pred"], a["args"]
    if pred == "attr":
        return value(args[2], env) == str((env.get(args[0]["ref"]) or {}).get(args[1], ""))
    if pred == "state":
        return related(args, env)
    if pred == "rel":
        return matches((env.get(args[1]["ref"]) or {}).get(args[0], []), value(args[2], env))
    if pred == "cmp" and len(args) == 4:
        return compared(args, env, PROGRAM.get("orders", {}))
    if pred == "cmp2":
        return compared2(args, env, PROGRAM.get("orders", {}))
    raise ValueError("the program cannot evaluate %s" % pred)


def assignments(refs, env, found):
    if not refs:
        yield env
        return
    first, rest = refs[0], refs[1:]
    if first["ref"] in env:
        yield from assignments(rest, env, found)
        return
    for o in found.get(first["kind"], []):
        yield from assignments(rest, {**env, first["ref"]: o}, found)


def holds(box, found, env=None):
    """Whether the box holds of the objects `found`: its referents some objects of their kinds (every one for
    `every`, none for `not`, the count's bound for `count`), its body and scope true of them."""
    env = env or {}

    def body(e):
        return all(holds(x, found, e) if "op" in x else atom(x, e) for x in box["body"])

    def scope(e):
        return box["scope"] is None or holds(box["scope"], found, e)
    if box["op"] == "or":
        return any(holds(x, found, env) for x in box["body"])
    every = [e for e in assignments(box["refs"], env, found) if body(e)]
    if box["op"] == "not":
        return not every
    if box["op"] == "every":
        return all(scope(e) for e in every)
    if box["op"] == "count":
        bound, number = box["count"]
        n = sum(1 for e in every if scope(e))
        return {"at least": n >= number, "at most": n <= number, "exactly": n == number}.get(bound, False)
    return any(scope(e) for e in every)


class Refusal(Exception):
    """A run's request refused: its reason and the names it names, and, refused at a node, the node runs that already
    ran, each with its outcome and cost, their trace and their cost (`spent`, r57)."""
    outcome = "refused"

    def __init__(self, reason, names, spent=None):
        super().__init__("%s: %s" % (reason, ", ".join(names)))
        self.reason, self.names = reason, names
        self.spent = {} if spent is None else {k: spent.get(k, d) for k, d in (("runs", []), ("trace", []),
                                                                              ("cost", 0.0))}


class Broken(Refusal):
    """A run failed as broken where a provider cannot answer what the adapter asks (decision 0115), never refused."""
    outcome = "broken"


UNNAMED = "shared referent the request does not name"
UNTAKEN = "graph node outcome no graph transition takes"
UNHELD = "graph node outcome whose graph transition's condition does not hold"


def requested(inputs, transitions=None):
    """Refused naming each requirement and the kind of each shared referent of its transition that the run's request
    (`inputs[<kind>]`) does not name, so no condition is evaluated of nothing (r44)."""
    names = []
    for t in PROGRAM["transitions"] if transitions is None else transitions:
        for b in t.get("binds") or []:
            if inputs.get(b["kind"]) is None:
                names += [n for n in (t.get("requirement"), b["kind"]) if n and n not in names]
    if names:
        raise Refusal(UNNAMED, names)


def seeded(binds, inputs, found):
    """{ref: object} of each shared referent of a transition: the object of its kind the read bindings return whose
    id the run's request names (`inputs[<kind>]`), never any of its kind; refused when the request names none."""
    requested(inputs, [{"binds": binds}])
    out = {}
    for b in binds or []:
        named = inputs[b["kind"]]
        out[b["ref"]] = next((o for o in found.get(b["kind"], []) if ident(o) == ident(named)), None)
    return out


def taken(t, last):
    outcome = t.get("outcome")
    if outcome is None:
        return True
    kind, _, reason = outcome.partition(": ")
    return kind == last.get("outcome") and (not (t.get("reason") or reason)
                                            or (t.get("reason") or reason) == last.get("reason"))


def ended(last):
    """The operation outcome a node's last reply ends with, a refusal with its reason."""
    outcome, reason = last.get("outcome"), last.get("reason")
    return "%s: %s" % (outcome, reason) if outcome == "refused" and reason else str(outcome)


def fanned(fan, found, env):
    """The read objects of a fan-out (r54): each object of its kind the read bindings return that its `every` box's
    body holds of, its other referents bound as `env` binds them."""
    box = {**fan["logic"], "op": "some", "scope": None}
    return [o for o in found.get(fan["kind"], []) if holds(box, found, {**env, fan["ref"]: o})]


def router(operation):
    """The edges out of the operation's node: each transition leaving it taken on the last reply, while its
    condition holds, its shared referents the objects the run's request names (`seeded`); the end when none is.
    A transition with a fan-out runs the node it reaches once for each of its read objects (`fanned`, r54), its
    trigger's referents the objects the run's request names (`triggered`), refused naming the node and the trigger
    referent the request does not name (r58) or the fan-out that holds no read object (r59), with the node runs that
    already ran, the outcome and cost of each (graph-runner r9, r10); one that forwards a referent with the read
    object the node run it leaves took (r51).
    A reply no transition leaving the node takes is refused, naming the node and the outcome, with the node runs
    that already ran, the outcome and cost of each (r57); so is one that a transition takes by its outcome when no
    transition it takes goes on, as the condition of each does not hold (graph-runner r13, i1338), where a
    transition taken on any outcome whose condition does not hold ends the run (graph-runner r4)."""
    def route(state):
        last, found = state.get("last") or {}, None
        leaving = [t for t in PROGRAM["transitions"] if (t["leaves"] or PROGRAM["entry"]) == operation]
        if not any(taken(t, last) for t in leaving):
            raise Refusal(UNTAKEN, [operation, ended(last)], state)
        out, unheld = [], False
        for t in leaving:
            if not taken(t, last):
                continue
            env = {}
            if t.get("condition") or t.get("fan-outs"):
                found = objects(state.get("inputs"), state) if found is None else found
                env = {**seeded(t.get("binds"), state.get("inputs") or {}, found),
                       **inherited(t.get("inherits"), last, found)}     # graph-runner r14, r15
                if t.get("condition") and not holds(t["condition"]["logic"], found, env):
                    unheld = unheld or t.get("outcome") is not None
                    continue
            if t.get("fan-outs"):
                env = triggered(t.get("names"), state.get("inputs") or {}, found, env)
                for f in t["fan-outs"]:
                    missing = unasked(f, t.get("names"), state.get("inputs") or {})
                    if missing:
                        raise Refusal(UNASKED, [t["reaches"]] + missing, state)
                    ranged = fanned(f, found, env)
                    if not ranged:
                        raise Refusal(EMPTY, [t["reaches"], called(f)], state)
                    out += [send(t["reaches"], state, {"kind": f["kind"], "object": o}) for o in ranged]
            elif t.get("forwards") and last.get("takes") and not t.get("exit"):
                out.append(send(t["reaches"], state, last["takes"]))
            elif (END if t.get("exit") else t["reaches"]) not in out:
                out.append(END if t.get("exit") else t["reaches"])
        if not out and unheld:
            raise Refusal(UNHELD, [operation, ended(last)], state)
        return out or [END]
    return route


def build():
    """The LangGraph state graph of the program, compiled: entered at its entry node."""
    import operator
    from typing import Annotated, TypedDict

    from langgraph.graph import StateGraph

    class State(TypedDict, total=False):     # node runs of one step each add their own, a fan-out's side by side
        inputs: dict
        arguments: dict
        takes: dict
        last: Annotated[dict, lambda held, said: said]
        cost: Annotated[float, operator.add]
        trace: Annotated[list, operator.add]
        runs: Annotated[list, operator.add]
        replies: Annotated[dict, lambda held, said: {**(held or {}), **(said or {})}]   # each node's last reply
    graph = StateGraph(State)
    for node in PROGRAM["nodes"]:
        graph.add_node(node["operation"], runner(node))
    graph.add_edge(START, PROGRAM["entry"])
    for node in PROGRAM["nodes"]:
        graph.add_conditional_edges(node["operation"], router(node["operation"]))
    return graph.compile()
