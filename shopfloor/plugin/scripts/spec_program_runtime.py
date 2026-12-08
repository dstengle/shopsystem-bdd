"""The runtime of a program `spec compile --target langgraph` writes (graphs r27-r35, i1244), embedded in the program's
source by spec_program_source so that the program runs alone, with LangGraph and the standard library: it imports no
module of the plugin and names no path of its own, taking the context folder, the plugin's home and its programs from
the constants the program sets before it (`CONTEXT`, `PLUGIN`, `PROGRAMS`, `PROGRAM`).

A node runs what its binding invokes: a script command as the CLI adapter runs it (`<program> <words> --json`, the
outcome read off the envelope, never off the exit), or a plugin agent headless (`claude -p` isolated with
`--setting-sources ""`, the agent applied with `--plugin-dir` and `--agent`, with the `--permission-mode` and the
`--allowedTools` its node grants, its outcome read from the JSON reply its
final result ends with, as exit 0 and success do not show the work done; stopped by SIGTERM on its timeout, its cost
read from the result). A node's edges are taken on its outcome and refusal reason, each only while its condition, the
logical form of its line's While clause, holds of the objects the read bindings return (`holds`), a referent its
trigger names too bound to the object the run's request names (`seeded`), never to any object of its kind; a run
whose request names no object of a shared referent's kind is refused before any node runs (`requested`, r44), and a
node's reply no transition leaving it takes refuses the run, naming the node and the outcome (`router`, r50)."""
import json
import re
import subprocess
import sys

AGENT_TIMEOUT = 3600
START, END = "__start__", "__end__"     # LangGraph's own names of a graph's start and end
PROGRAM, PROGRAMS, CONTEXT, PLUGIN = {}, {}, ".", "."     # the program sets them after this source


def reply(outcome, reason=None, content=None, cost=0.0):
    return {"outcome": outcome, "reason": reason, "content": content, "cost": cost}


def run_script(command, arguments=()):
    """A script command run in the context folder: its envelope's outcome, first reason and content."""
    words = command.split()
    found = subprocess.run([sys.executable, PROGRAMS.get(words[0], words[0]), *words[1:], "--json", *arguments],
                           capture_output=True, text=True, cwd=CONTEXT)
    try:
        said = json.loads(found.stdout)
    except ValueError:
        return reply("broken", (found.stderr or found.stdout).strip())
    first = (said.get("errors") or [{}])[0]
    return reply(said.get("outcome"), first.get("reason"), said.get("content"))


def run_agent(agent, prompt, timeout=AGENT_TIMEOUT, grants=None):
    """A plugin agent run headless: the outcome and reason of the JSON reply its final result ends with. It runs with
    the permission mode and the allowed tools its node grants (r48, r49), which `--setting-sources ""` leaves it
    without otherwise."""
    args = ["claude", "-p", prompt, "--output-format", "json", "--setting-sources", "", "--plugin-dir", PLUGIN,
            "--agent", agent]
    grants = grants or {}
    if grants.get("permission mode"):
        args += ["--permission-mode", grants["permission mode"]]
    if grants.get("allowed tools"):
        args += ["--allowedTools", *grants["allowed tools"]]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=CONTEXT)
    try:
        out, err = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        process.terminate()
        process.communicate()
        return reply("broken", "timed out")
    try:
        result = json.loads(out)
    except ValueError:
        return reply("broken", (err or out).strip())
    cost = float(result.get("total_cost_usd") or 0.0)
    found = re.findall(r"\{[^{}]*\"outcome\"[^{}]*\}", str(result.get("result") or ""))
    if not found:
        return reply("broken", "no JSON reply", cost=cost)
    said = json.loads(found[-1])
    return reply(said.get("outcome"), said.get("reason"), said, cost)


def prompt(node, state):
    return ("Carry out the operation %s with the inputs %s. End your reply with one JSON object: "
            '{"outcome": "done" | "refused" | "failed", "reason": "<the reason of a refusal>"}.'
            % (node["operation"], json.dumps(state.get("inputs", {}))))


def runner(node):
    """The node's function: runs its binding, keeps its reply as the state's last."""
    def run(state):
        bound = node.get("invokes") or {}
        if "script command" in bound:
            said = run_script(bound["script command"], state.get("arguments", {}).get(node["operation"], []))
        elif "plugin agent" in bound:
            said = run_agent(bound["plugin agent"], prompt(node, state), grants=node.get("grants"))
        else:
            said = reply(None)
        return {"last": {"operation": node["operation"], **said}, "cost": state.get("cost", 0.0) + said["cost"],
                "trace": state.get("trace", []) + [[node["operation"], said["outcome"], said["reason"]]]}
    return run


def objects():
    """{kind: [object]} of every read binding: its operation's command run, its content the objects in model form."""
    out = {}
    for kind, read in PROGRAM["reads"].items():
        said = run_script(read["command"]) if read.get("command") else reply(None)
        content = said["content"]
        out[kind] = content if isinstance(content, list) else [] if content is None else [content]
    return out


def ident(x):
    return x.get("id", x.get("name", json.dumps(x, sort_keys=True))) if isinstance(x, dict) else x


def matches(held, other):
    held = held if isinstance(held, list) else [held]
    return any(ident(h) == ident(other) for h in held)


def value(x, env):
    if isinstance(x, dict) and "ref" in x:
        return env.get(x["ref"], (x.get("value") or "").strip("`"))
    return str(x).strip("`")


def point(order, v):
    """The point of the value `v` in an attribute's order (spec_lf_order's `key`, its order and values as the program
    holds them), a tuple to compare, or None when it is no point of it."""
    v, how = str(v).strip("`\""), order.get("order")
    if how == "by number" and re.fullmatch(r"\d+(?:\.\d+)*", v):
        parts = [int(n) for n in v.split(".")][:6]
        return tuple(parts + [0] * (6 - len(parts)))
    if how == "number" and re.fullmatch(r"-?\d+(?:\.\d+)?", v):
        return (float(v),)
    if how == "time" and re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?Z?)?", v):
        return tuple(([int(n) for n in re.findall(r"\d+", v)] + [0] * 6)[:6])
    if how == "text":
        return (v,)
    if how == "as listed" and v in order.get("values", []):
        return (order["values"].index(v),)
    return None


def compared(args, env):
    """Whether an attribute's value comes `after` or `before` the clause's value in the attribute's order."""
    x, term, op, bound = args
    order = PROGRAM.get("orders", {}).get("%s.%s" % (x["kind"], term), {})
    held = (env.get(x["ref"]) or {}).get(term)
    mine, theirs = point(order, held) if held is not None else None, point(order, value(bound, env))
    if mine is None or theirs is None:
        return False
    return mine > theirs if op == "after" else mine < theirs if op == "before" else False


def atom(a, env):
    pred, args = a["pred"], a["args"]
    if pred == "attr":
        return value(args[2], env) == str((env.get(args[0]["ref"]) or {}).get(args[1], ""))
    if pred == "state":
        roles = {r[0]: r[1] for r in args[2] if len(r) == 2}
        phrase = PROGRAM["relations"].get(args[0], args[0])
        subject = env.get(roles["subject"]["ref"]) or {}
        return matches(subject.get(phrase, []), value(roles["object"], env))
    if pred == "rel":
        return matches((env.get(args[1]["ref"]) or {}).get(args[0], []), value(args[2], env))
    if pred == "cmp" and len(args) == 4:
        return compared(args, env)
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
    """A run's request refused: its reason and the names it names."""
    def __init__(self, reason, names):
        super().__init__("%s: %s" % (reason, ", ".join(names)))
        self.reason, self.names = reason, names


UNNAMED = "shared referent the request does not name"
UNTAKEN = "graph node outcome no graph transition takes"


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


def router(operation):
    """The edges out of the operation's node: each transition leaving it taken on the last reply, while its
    condition holds, its shared referents the objects the run's request names (`seeded`); the end when none is.
    A reply no transition leaving the node takes is refused, naming the node and the outcome (r50)."""
    def route(state):
        last, found = state.get("last") or {}, None
        leaving = [t for t in PROGRAM["transitions"] if (t["leaves"] or PROGRAM["entry"]) == operation]
        if not any(taken(t, last) for t in leaving):
            raise Refusal(UNTAKEN, [operation, ended(last)])
        out = []
        for t in leaving:
            if not taken(t, last):
                continue
            if t.get("condition"):
                found = objects() if found is None else found
                env = seeded(t.get("binds"), state.get("inputs") or {}, found)
                if not holds(t["condition"]["logic"], found, env):
                    continue
            out.append(END if t.get("exit") else t["reaches"])
        return list(dict.fromkeys(out)) or [END]
    return route


def build():
    """The LangGraph state graph of the program, compiled: entered at its entry node."""
    from typing import TypedDict

    from langgraph.graph import StateGraph

    class State(TypedDict, total=False):
        inputs: dict
        arguments: dict
        last: dict
        cost: float
        trace: list
    graph = StateGraph(State)
    for node in PROGRAM["nodes"]:
        graph.add_node(node["operation"], runner(node))
    graph.add_edge(START, PROGRAM["entry"])
    for node in PROGRAM["nodes"]:
        graph.add_conditional_edges(node["operation"], router(node["operation"]))
    return graph.compile()
