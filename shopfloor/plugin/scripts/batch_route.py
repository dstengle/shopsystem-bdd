"""`work batch route <batch> --from <operation> --outcome <outcome> --reply <file> [--task t | --item i | --finding f]`
(decision 0193, batches r318, r338, r333): the batches service routes a node run of batches.run, the graph node it
ran (its operation, `--from`), the operation outcome it ended with and its reply, and returns every next request the
transition lines leaving the node take on that outcome (batch_route_build's routing decisions), each holding every thing
its operation takes, with the requirement id of its line (`lines`); an exit line gives the run's end (`ends`), its exit
node (r333). A node run whose outcome (and refusal reason) no transition leaving its node holds is refused, naming the
graph node, the outcome, each reason the node run replied (`replied reason:<reason>`) and the `graph node outcome no
graph transition takes` reason (r338, r355), so the run's refusal carries the node's own; one that replied a reason
and that the decisions taken route to no next request and no exit is refused alike, with the `graph node refused with
no next request` reason (r349). The batch is read, never written: routing keeps each correction
it requests, as under way, and each that completed (r288) beside the batch brief (r404, batch_corrections), at the run's entry the driving run that
holds the batch (r414, r415, batch_driving), and a settled open question on its item with its answer (r544,
r545, batch_route_settle); a batch that another run holds ends the run refused there (r413).

The reply (`--reply`) is the node's: a response envelope (`{outcome, errors: [{reason, names}], content}`), whose
errors give the refusal's reasons and names (`file:<path>`, `question:<text>`); an implementer's reply
(`{report, question}`), whose question refuses its request with the `open question` reason; an agent's reply
(`{outcome, reason}`), whose reason is the node run's own, as of its failed outcome (r355), a settler's naming its
answer or the prior change beside it (`answer:<text>`, `prior change:<text>`); or plain text, the question an open
question asks. A node run of a settler is about the question `--open-question` gives, one of a correction (`--finding`), or
of a settler whose question was on a review finding, about the item that finding cites and its task.
`--lines` lists every routing decision with its line, node, outcome, reason and the operation it reaches, so a
compile names a line with no decision or a decision with no line."""
import json
from pathlib import Path

import batch_driving
import batch_findings
import batch_fix
import batch_plan
import batch_route_build
import batch_route_conclude  # noqa: F401  registers the refused concludes' and mends' decisions (r381, r382, r451-r454)
import batch_route_failures  # noqa: F401  registers the kept test failures' decisions (r534, r535, reviews r40-r42)
import batch_route_resume  # noqa: F401  registers the resumed batch's running tasks' decisions (r370, r396-r398)
import batch_route_review  # noqa: F401  registers the submit, brief, review, conclude and correct lines' decisions
import batch_route_settle  # noqa: F401  registers the open question lines' decisions (r536-r545, r548-r551, r557, r558)
import batch_route_watched  # noqa: F401  registers the breaking context checks' decisions (r566, r567)
import domain_model
from plumbing.domain_envelope import Response
from plumbing.shop_files import Refused

UNTAKEN = "graph node outcome no graph transition takes"
NOWHERE = "graph node refused with no next request"
SETTLE = "settlers.settle"
TASKED = ("implementers.build", "implementers.repair", SETTLE, "batches.finish")
SETTLED = {"answer": "answer", "prior_change": "prior change"}     # a settler's reply: what each part of it names
ENTRY = "batches.run"
FOUND = ("implementers.correct",)       # a node run about a review finding, whose item it cites


def add_parser(cmds):
    s = cmds.add_parser("route", help="route a node run of batches.run: the next requests the transitions leaving its "
                                      "node take on its outcome, each with every thing its operation takes")
    s.add_argument("batch", nargs="?", help="the batch, as batch-<n>")
    s.add_argument("--from", dest="node", help="the graph node the run ran, as its operation <service>.<operation>")
    s.add_argument("--outcome", help="the operation outcome the node run ended with: done, returned or refused")
    s.add_argument("--reply", help="the file holding the node's reply")
    s.add_argument("--task", help="the task the node run was about, as t<k>")
    s.add_argument("--item", help="the item the node run was about")
    s.add_argument("--finding", help="the review finding the node run was about, as f<m>")
    s.add_argument("--open-question", help="the open question the node run of a settler was about")
    s.add_argument("--lines", action="store_true", help="list every routing decision with its requirement id")


def reply(path):
    """(reasons, names, text) of the node's reply in the file `path` (none: no reply)."""
    if not path:
        return [], [], ""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as why:
        raise Refused("work batch route: no reply %s (%s)" % (path, why.strerror), reason="no reply",
                      names=["file:%s" % path]) from None
    try:
        found = json.loads(text)
    except ValueError:
        return [], [], text
    if not isinstance(found, dict):
        return [], [], text
    if str(found.get("question") or "").strip():
        return ["open question"], ["question:%s" % found["question"].strip()], text
    given = ["%s:%s" % (name, str(found[k]).strip()) for k, name in SETTLED.items() if str(found.get(k) or "").strip()]
    errors = [e for e in found.get("errors") or [] if isinstance(e, dict)]
    if not errors and str(found.get("reason") or "").strip():     # an agent's reply, its own reason (r355)
        return [str(found["reason"]).strip()], given, text
    return [str(e.get("reason")) for e in errors], given + [str(n) for e in errors for n in e.get("names") or []], text


def taken(node, outcome, reasons):
    """The routing decisions whose transition leaves `node` and holds `outcome` and one of `reasons` (or any)."""
    return [d for d in batch_route_build.DECISIONS if d.node == node and d.outcome == outcome
            and (d.reason is None or d.reason in reasons)]


def _operations(root):
    try:
        model = domain_model.load(root)
    except Refused:       # a context with no domain model: nothing to check a request against
        return {}
    return {"%s.%s" % (s, o.name): [p.name for p in o.parameters] for s, found in model.services.items()
            for o in found.operations}


def checked(requests, operations):
    """Each request holds a thing of every parameter its operation takes: one that does not is the routing's fault."""
    for found in requests:
        missing = [p for p in operations.get(found["operation"], ()) if p not in found]
        if missing:
            raise RuntimeError("work batch route: a request of %s holds no %s" % (found["operation"], ", ".join(missing)))
    return requests


def _run(root, batch, node, args, reasons, names, text):
    item, task = _cited(root, batch, node, args), None
    if args.task or (item and node in TASKED + FOUND):
        task = next((t for t in batch.tasks if t.task == args.task or (args.task is None and t.item == item)), None)
        if task is None:
            named = args.task or item
            raise Refused("work batch route: %s has no task %s" % (batch.name, named), reason="task not in batch",
                          names=["task:%s" % named])
    if node in TASKED and task is None:
        raise Refused("work batch route: a node run of %s names its task (--task)" % node, reason="task not named",
                      names=["graph node:%s" % node])
    return batch_route_build.Run(root, batch, task, item, args.finding, reasons, names, text, args.reply,
                                 asked=args.open_question)


def _cited(root, batch, node, args):
    """The item the node run is about: for a run about a review finding, the item the finding cites; a settler's is
    about one where its question was on a finding."""
    if node not in FOUND and not (node == SETTLE and args.finding):
        return args.item
    if not args.finding:
        raise Refused("work batch route: a node run of %s names its review finding (--finding)" % node,
                      reason="finding not named", names=["graph node:%s" % node])
    found = next((f for r in batch_findings.reviews(root, batch.name) for f in r.findings
                  if f.fid == args.finding and f.item), None)
    if found is None:
        raise Refused("work batch route: %s has no review finding %s citing an item" % (batch.name, args.finding),
                      reason="finding not in batch", names=["review finding:%s" % args.finding])
    return found.item


def _refusal(node, outcome, reasons):
    return ["graph node:%s" % node, "operation outcome:%s" % (outcome or "none")] + [
        "replied reason:%s" % r for r in reasons]


def _nowhere(node, outcome, reasons):
    """r349: a node run that replied a reason and that its decisions route to no next request and no exit is refused,
    naming the node, its outcome and its own reasons, so the run ends refused with them."""
    raise Refused("work batch route: %s %s (%s) is routed to no next request" % (node, outcome, "; ".join(reasons)),
                  reason=NOWHERE, names=_refusal(node, outcome, reasons))


def merged(requests):
    """`requests` with the repairs of one task that one refusal leads to made one, holding what each holds and the
    lines of each, so the task is repaired once: the several reasons of a refused finish (i1464), or the scenarios the
    last task breaks alone and those the tasks break together, of a refused submit (r460, r461)."""
    out = {}
    for k, made in enumerate(requests):
        key = made["task"] if made["operation"] == "implementers.repair" else k
        held = out.setdefault(key, made)
        if held is made:
            continue
        out[key] = {name: held[name] + [v for v in value if v not in held[name]] if isinstance(value, list)
                    else held[name] or value for name, value in made.items()}
    return list(out.values())


def route(root, args):
    """The routed node run's response: returned with its next requests and end, or refused when no transition takes
    its outcome."""
    if args.lines:
        return Response("returned", [{"line": d.line, "node": d.node, "outcome": d.outcome, "reason": d.reason,
                                      "reaches": d.reaches, "precondition": d.precondition, "exit": d.exit}
                                     for d in batch_route_build.DECISIONS])
    if not args.batch or not args.node:
        raise Refused("work batch route: name the batch and the node run's operation (--from)", reason="bad usage",
                      names=["batch:%s" % args.batch, "graph node:%s" % args.node])
    batch = batch_plan.find(root, args.batch)
    reasons, names, text = reply(args.reply)
    decisions = taken(args.node, args.outcome, reasons)
    if not decisions:
        said = [args.node, args.outcome or "none"] + reasons
        raise Refused("work batch route: no transition leaving %s takes %s" % (
            args.node, " ".join(w for w in said[1:])), reason=UNTAKEN, names=_refusal(args.node, args.outcome, reasons))
    run = _run(root, batch, args.node, args, reasons, names, text)
    run.held = batch_driving.enter(root, batch) if args.node == ENTRY else None
    if args.node in FOUND and args.outcome == "done":      # before a decision reads the finding's status (r288, i1820)
        batch_fix.completed(root, batch, args.finding)
    requests, end, operations = [], None, _operations(root)
    for decision in decisions:
        found = decision.decide(run)
        if isinstance(found, dict):
            end = found["ends"]
        for made in (found if isinstance(found, list) else []):
            requests.append(dict(made, lines=[decision.line]))
    if args.node in ("batches.finish", "batches.submit"):      # one repair of a task for one refusal (i1464, i1560)
        requests = merged(requests)
    if reasons and not requests and end is None:
        _nowhere(args.node, args.outcome, reasons)
    return Response("returned", {"batch": batch.name, "from": args.node, "outcome": args.outcome,
                                 "requests": checked(requests, operations), "ends": end})


def text(content):
    if isinstance(content, list):
        return "".join("%s: %s %s%s -> %s\n" % (d["line"], d["node"], d["outcome"] or "-",
                                                 " (%s)" % d["reason"] if d["reason"] else "",
                                                 d["reaches"] or "exit %s" % d["exit"])
                       for d in content)
    lines = ["request: %s %s (%s)" % (r["operation"], ", ".join("%s %s" % (k, v) for k, v in r.items()
                                                               if k not in ("operation", "lines")), ", ".join(r["lines"]))
             for r in content["requests"]]
    if content["ends"]:
        lines.append("ends: %s%s" % (content["ends"]["outcome"], " (%s)" % content["ends"]["reason"]
                                     if content["ends"]["reason"] else ""))
    return "".join(line + "\n" for line in lines) or "no request\n"


def cmd_route(args):
    found = route(args.root, args)
    if not args.json:
        print(text(found.content), end="")
    return found
