"""Handlers of batches' node runs routed (r318, r338, r333, i1380, decision 0193), first in their keys' chains: the
Givens kept as kinds and facts, then bound to what `work batch route --lines` lists. A transition the Givens say holds
the node run's outcome and no precondition is the first routing decision listed that holds no reason and no precondition
and reaches an operation, its referent the thing of the task that operation takes; a node no transition leaves on the
outcome is the first node listed with an outcome (done, returned, refused) no decision of it holds. The When runs `work
batch route <batch> --from <node> --outcome <outcome> [--task <task>] --json` over batches_world's batch, and the Thens
read its response: the next request of the operation, holding the referent; or the refusal naming the node, the outcome,
the reason the node run replied (its reply refused with a reason no transition holds) and the reason."""
import json
import sys
from pathlib import Path

import batch_plan

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
GROUPS = {"g318", "g338", "g333", "g349", "g355"}
AGENTS = ("implementers.build", "implementers.repair", "implementers.correct", "reviews.review")
REASONS = ("tests failing", "no branch", "no reply reason")      # a refusal reason the node run replies
BOUND = ("replied reason", "operation outcome")     # a Then's thing first bound to what the refusal names


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("routed", {"kinds": {}, "facts": [], "bound": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@W.local("GivenK")
@W.local("GivenDoes")
def given(step):
    """`a graph node g1` kept as a kind; `the graph transition g2 leaves the graph node g1` as a fact, a subject `no
    graph transition` as None, an object `no precondition` as `none`."""
    if not mine(step):
        return False
    w = world(step)
    if step.template == "GivenK":
        w["kinds"][step.names[0]] = step.kind
        return None
    subject = None if (step.subject or "").startswith("no ") else step.names[0]
    held = step.names[-1] if len(step.names) > (1 if subject else 0) else "none"
    w["facts"].append((subject, step.term, held))
    return None


def _facts(w, term):
    return [(s, o) for s, t, o in w["facts"] if t == term]


def _lines(step):
    done = T.run_batch(step, "route", "--lines", "--json")
    assert done.returncode == 0, (done.stdout, done.stderr)
    return json.loads(done.stdout)["content"]


def _bind(step, w, lines, task):
    """(node, outcome, the task to name or None) the Givens describe, each instance bound to its value."""
    (run, node), = _facts(w, "for")[:1]
    replied = any(w["kinds"].get(o) == "replied reason" for s, o in _facts(w, "has") if s == run)
    if replied and any(s is None for s, _ in _facts(w, "leave")):
        return _failed(w, lines, node, run)
    if replied:
        return _refused(w, lines, node, task)
    outcome = next(o for s, o in _facts(w, "has") if s == run)
    if any(s is None for s, _ in _facts(w, "leave")):      # no transition leaves the node on the outcome (r338)
        taken = {(d["node"], d["outcome"]) for d in lines if d["reason"] is None}
        reasons = {d["reason"] for d in lines if d["reason"]}
        found = next((d["node"], "refused") for d in lines if d["outcome"] and (d["node"], "refused") not in taken)
        w["bound"].update({node: found[0], outcome: found[1]})
        w["replied"] = next(r for r in REASONS if r not in reasons)     # a reason no transition holds
        return found + (None,)
    reached = next(o for s, o in _facts(w, "reach"))
    if w["kinds"].get(reached) == "exit node":      # a transition to an exit node (r333)
        decision = next(d for d in lines if d["outcome"] and d["reason"] is None and not d["precondition"]
                        and not d["reaches"])
        w["bound"].update({node: decision["node"], outcome: decision["outcome"], reached: decision.get("exit")})
        return decision["node"], decision["outcome"], task      # the task its node's run is about, where it takes one
    decision = next(d for d in lines if d["outcome"] and d["reason"] is None and not d["precondition"]
                    and d["reaches"])
    operation = next(o for s, o in _facts(w, "for") if s == reached)
    referent = next(o for s, o in _facts(w, "take") if s == operation)
    w["bound"].update({node: decision["node"], outcome: decision["outcome"], operation: decision["reaches"],
                       referent: ("task", task)})
    return decision["node"], decision["outcome"], task


def _refused(w, lines, node, task):
    """A refused node run its decisions route nowhere (r349): the first node whose refused outcome a transition holding
    no reason and a precondition takes (its precondition not holding at a first refusal), replying a reason no
    transition holds."""
    found = next(d["node"] for d in lines if d["outcome"] == "refused" and d["reason"] is None and d["precondition"])
    reasons = {d["reason"] for d in lines if d["reason"]}
    w["replied"] = next(r for r in REASONS if r not in reasons)
    replied = next(k for k, kind in w["kinds"].items() if kind == "replied reason")
    w["bound"].update({node: found, replied: w["replied"]})
    return found, "refused", task


def _failed(w, lines, node, run):
    """An agent's failed node run no transition takes (r355): the first agent node no decision holds `failed` of,
    replying the agent's own reason (`{"outcome": "failed", "reason": ...}`), its outcome and reason bound."""
    found = next(a for a in AGENTS if a in {d["node"] for d in lines}
                 and not any(d["node"] == a and d["outcome"] == "failed" for d in lines))
    outcome = next(o for s, o in _facts(w, "has") if s == run and w["kinds"].get(o) == "operation outcome")
    replied = next(o for s, o in _facts(w, "has") if s == run and w["kinds"].get(o) == "replied reason")
    w["replied"], w["agent"] = "the agent's own reason, %s" % replied, True
    w["bound"].update({node: found, outcome: "failed", replied: w["replied"]})
    return found, "failed", None


@first("WhenRuns", "`work batch route`")
def routes(step):
    """`the driver routes the node run n1 with the batch b1`: the route of the node run as the Givens bind it."""
    if not mine(step):
        return False
    w = world(step)
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    name = T.batch_name(step, step.names[-1])
    task = batch_plan.find(step.repo, name).tasks[0].task
    node, outcome, named = _bind(step, w, _lines(step), task)
    reply = []
    if w.get("replied"):      # the node run's reply: refused with its own reason (r338), an agent's (r355)
        path = T.outside(step) / "replied.json"
        said = {"outcome": outcome, "reason": w["replied"]} if w.get("agent") else {
            "outcome": outcome, "errors": [{"reason": w["replied"], "names": []}], "content": None}
        path.write_text(json.dumps(said), encoding="utf-8")
        reply = ["--reply", str(path)]
    w["outcome"] = outcome
    done = T.run_batch(step, "route", name, "--from", node, "--outcome", outcome,
                       *(["--task", named] if named else []), *reply, "--json")
    w["response"] = json.loads(done.stdout)
    return None


def _response(step):
    found = world(step).get("response")
    assert found is not None, step.text
    return found


@first("ThenPrints", "`work`")
@first("ThenDoes", "write")
def returns(step):
    """`the batches service returns the next request n2`: the route returned next requests, each a candidate of n2;
    `... the exit node e1`: the route returned the run's end, the outcome of batches.run the transition's line exits
    with (r333)."""
    if not mine(step):
        return False
    found, w = _response(step), world(step)
    if w["kinds"].get(step.names[-1]) == "exit node":
        want = w["bound"].get(step.names[-1])
        ends = found["outcome"] == "returned" and found["content"]["ends"]
        assert want and ends and ends["outcome"] == want, (step.text, want, found)
        return None
    assert found["outcome"] == "returned" and found["content"]["requests"], (step.text, found)
    world(step)["bound"][step.names[-1]] = list(found["content"]["requests"])
    return None


def _narrow(step, keep):
    w = world(step)
    held = [r for r in w["bound"].get(step.names[0], []) if keep(r)]
    assert held, (step.text, w["bound"], _response(step))
    w["bound"][step.names[0]] = held


@first("ThenDoes", "for")
def is_for(step):
    """`the next request n2 is for the operation o2`: a next request of the operation the transition reaches."""
    if not mine(step):
        return False
    want = world(step)["bound"][step.names[-1]]
    _narrow(step, lambda r: r["operation"] == want)
    return None


@first("ThenDoes", "holds")
def holds(step):
    """`the next request n2 holds the referent r1`: the request names the referent as the thing of its kind."""
    if not mine(step):
        return False
    kind, value = world(step)["bound"][step.names[-1]]
    _narrow(step, lambda r: r.get(kind) == value)
    return None


@first("ThenDoes", "refuse")
def refuses(step):
    """`the batches service refuses this request`: the route refused, changing nothing."""
    if not mine(step):
        return False
    found = _response(step)
    assert found["outcome"] == "refused", (step.text, found)
    return None


@first("ThenDoes", "name")
def names(step):
    """`the batches service names the graph node g1` (the operation outcome o1, `<reason>`): the refusal names it."""
    if not mine(step):
        return False
    errors = _response(step)["errors"]
    if not step.names:      # a code: the reason
        assert step.nps[0].strip("`") in [e["reason"] for e in errors], (step.text, errors)
        return None
    w = world(step)
    said = [n for e in errors for n in e["names"]]
    kind = next((k for k in BOUND if step.nps[-1].startswith("the %s " % k)), None)
    if step.names[-1] not in w["kinds"] and kind:     # bound to what the refusal names, the node run's read next (r338, r349)
        found = [n.split(":", 1)[1] for n in said if n.startswith(kind + ":")]
        assert found, (step.text, errors)
        w["kinds"][step.names[-1]], w["bound"][step.names[-1]] = kind, found[0]
        return None
    want = "%s:%s" % (w["kinds"][step.names[-1]], w["bound"][step.names[-1]])
    assert want in said, (step.text, errors)
    return None


@first("ThenDoes", "has")
def has(step):
    """`the node run n1 has the replied reason r1`: the reason the refusal named is the one the node run replied; `...
    the operation outcome o1`: the outcome the refusal named is the one the node run was routed with (r349)."""
    if not mine(step):
        return False
    w = world(step)
    if w["kinds"].get(step.names[-1]) == "operation outcome":
        assert w["bound"].get(step.names[-1]) == w.get("outcome"), (step.text, w["bound"], w.get("outcome"))
        return None
    assert w["bound"].get(step.names[-1]) == w.get("replied"), (step.text, w["bound"], w.get("replied"))
    return None
