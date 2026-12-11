"""`spec compile` (graphs r1-r14, i1223): a specification's requirement lines, or one capability's, compiled into a graph
of the operations they name and the transitions between them, read from each line's logical form (spec_lf, the form
`spec parse --form` prints), never from a second notation.

- A node (`nodes`) of each operation a line's trigger requests (the line governs it, r1), its response requests (r2)
  or its trigger replies to (the replied operation, r3), holding every operation outcome the domain model declares of
  the operation: `done`, `returned`, `passed`, `failed`, and `refused` once for each of its reasons
  (`refused: <reason>`), or once when it has none.
- A transition (`transitions`) of each request a line's response makes, outside a `not` box, when the line has a
  trigger (r6): for the requirement, leaving the node of the operation its trigger requests (r4) or replies to (r5),
  no node of another trigger, reaching the node of the operation the response requests, and holding the operation
  outcome its trigger is on (a complete `done`, a return `returned`, a refusal `refused` or `refused: <reason>`, a
  failure `failed`, r7), the refusal's replied reason (r8) and the line's While clause, its precondition (r9).
- Its gaps (`gaps`): each outcome of a node that no line handles, no trigger being on it (r10, r14), and each operation
  a line triggered by a service governs that no line's response requests (r11).

A graph declaration (the model element `graph <service>.<operation>`, i1256) is a graph behind a port: compiled for
its operation (`operation`), the graph's lines are its members alone, the requirements of each group whose `graph:`
line names the operation (r25, r26), its `entry` the node of that operation, whose outcomes are the graph's exits
(r76); an operation a member line requests is one node, whatever is behind it (r23). An operation with no graph
declaration is refused, naming it and every declared graph (r24). A transition's `fan-outs` are its line's requests of every thing, each with its restrictions (spec_graph_fans', r65). Its
`exits` are an exit node of each outcome of that operation (r75), never an unhandled outcome; a member line whose response completes, returns,
refuses or fails the request of the operation reaches that outcome (`Line.reaches`), a transition to its exit node
(`exit`, its `reaches` none, r36), and an outcome no member line reaches is a missing exit (`gaps`' `missing`, r37,
i1268); an outcome a member line reaches that the operation does not have is an exit node too, and a gap
(`undeclared`, r77, i1276); a member requirement no routing decision of its service takes and a routing decision taking no member
requirement are its gaps too (`unrouted`, `unheld`, spec_graph_routes', r66, r67, i1382), and so is each outcome and
refusal reason of an operation a member line requests that no member line handles (`unanswered`, `unreplied`,
spec_graph_answers', r71, r72, i1393). A request a response names (`the request to add the note`) is no request the response makes.

`compiled(root, capability, operation)` gives the graph as a dict (`built`, of lines already read, langgraph_target's);
spec_graph_render prints it as text, JSON or a Mermaid flowchart. A line that does not parse is left out."""
import re

import spec_graph_fans
from plumbing import layout
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref

REPLIES = {"complete": "done", "return": "returned", "refuse": "refused", "fail": "failed"}
REFUSED = "refused"


UNDECLARED = "operation with no graph declaration"


def requirement_lines(root, capability=None, members=None):
    """(id, line) of each requirement of the context, or of the capability `capability` alone, or of `members` (ids)
    alone."""
    import adapter_annotate
    return [(i, t) for i, t in adapter_annotate.requirement_lines(root)
            if (capability is None or i.split("#")[0] == capability) and (members is None or i in members)]


def members(root, operation):
    """The ids of the requirements whose group's `graph:` line names `operation`: its graph declaration's."""
    import spec_read
    out = set()
    for path in sorted(layout.located(root).capabilities.glob("*.md")):
        doc = spec_read.capability(path)
        out |= {"%s#%s" % (doc.name, q.id) for g in doc.groups if operation in g.graphs for q in g.requirements}
    return out


def declared(model, operation):
    """Refused unless the model declares a graph of `operation`, naming it and every graph declaration."""
    if operation not in model.graphs:
        raise Refused("%s: %s (the declared graphs: %s)" % (UNDECLARED, operation, ", ".join(model.graphs) or "none"),
                      reason=UNDECLARED, names=[operation, *model.graphs])


def outcomes(model, op):
    """The operation outcomes the domain model declares of the operation `op` (`<service>.<operation>`)."""
    service, _, name = op.rpartition(".")
    found = model.services[service].operation(name) if service in model.services else None
    out = []
    for o in found.outcomes if found is not None else ():
        out += ["%s: %s" % (REFUSED, r) for r in o.reasons] if o.kind == REFUSED and o.reasons else [o.kind]
    return out


def _atoms(items, inside_not=True):
    for x in items:
        if isinstance(x, Atom):
            yield x
        elif isinstance(x, Box) and (inside_not or x.op != "not"):
            yield from _atoms(x.body, inside_not)
            if x.scope:
                yield from _atoms(x.scope.body, inside_not)


def _replied(atom):
    return atom.pred == "request" and isinstance(atom.args[0], Ref)


def _by_service(atom):
    """True of a request whose requester, its subject, is a service."""
    who = next((r[1] for r in atom.args[4] if len(r) == 2 and r[0] == "subject"), None)
    return isinstance(who, Ref) and who.kind == "service"


class Line:
    """What one line's logical form says to the graph: the operations its trigger requests (`governs`, with whether a
    service requests it), the request its trigger replies to (`replied`, its outcome and reason), the operations its
    response requests (`requests`), and whether it has a trigger and a precondition; its trigger's part (`when`), its
    While clause's box (`condition`) and its response's part (`response`)."""

    def __init__(self, ident, text, form):
        import spec_lf_reply
        self.ident, self.text = ident, " ".join(text.split())
        trigger = next((p for p in form.parts if p.op in ("when", "if")), None)
        said = list(_atoms(trigger.body)) if trigger else []
        self.trigger, self.when = trigger is not None, trigger
        self.condition = next((p for p in form.parts if p.op == "while"), None)
        self.precondition = self.condition is not None
        self.governs = [(a.args[1], _by_service(a)) for a in said if a.pred == "request" and not _replied(a)]
        self.replied, self.outcome, self.reason = None, None, None
        for a in (a for a in said if _replied(a)):
            ref = a.args[0]
            acts = [e for e in said if e.pred == "event" and e.args[1] in REPLIES
                    and any(len(r) == 2 and r[1] == ref for r in e.args[3][1:])]
            self.replied = a.args[1]
            self.outcome = REPLIES[acts[0].args[1]] if acts else None
            self.reason = next((spec_lf_reply.reason_text(r) for r in said
                                if spec_lf_reply.reasoned(r) and r.args[1] == ref), None)
        self.response = next((p for p in form.parts if p.op == "response"), None)
        response = [a for p in form.parts if p.op == "response" for a in _atoms(p.body, inside_not=False)]
        self.requests = [a.args[1] for a in response if a.pred == "request" and not isinstance(a.args[0], Ref)]
        self.reaches = reached(said + response, response, self.governs)

    def handled(self):
        """The outcome its trigger is on, as a node holds it: `refused: <reason>` of a refusal on a reason."""
        if self.outcome == REFUSED and self.reason:
            return "%s: %s" % (REFUSED, self.reason)
        return self.outcome

    def while_text(self):
        """The text of its While clause, read off the line once the form says it has one."""
        if not self.precondition:
            return None
        found = re.match(r"While (.*?), (?:when|if) ", self.text) or re.match(r"While (.*?), the ", self.text)
        return found.group(1) if found else self.text


def reached(said, response, governs):
    """(operation, outcome) of each request the response completes, returns, refuses or fails: the request a referent
    names (`the request to add the note`), or the request the trigger makes; a refusal on a reason `refused: <r>`."""
    import spec_lf_reply
    out = []
    for e in (e for e in response if e.pred == "event" and e.args[1] in REPLIES):
        ref = next((r[1] for r in e.args[3] if len(r) == 2 and r[0] == "object" and isinstance(r[1], Ref)
                    and r[1].kind == "request"), None)
        if ref is None:
            continue
        op = next((a.args[1] for a in said if a.pred == "request" and a.args[0] == ref), None)
        op = op or (governs[0][0] if ref.origin == "indexical" and governs else None)
        reason = next((spec_lf_reply.reason_text(r) for r in said if spec_lf_reply.reasoned(r) and r.args[1] == ref),
                      None)
        outcome = REPLIES[e.args[1]]
        if op is not None:
            out.append((op, "%s: %s" % (outcome, reason) if outcome == REFUSED and reason else outcome))
    return out


def lines(root, capability=None, held=None):
    """The Line of each requirement of the context (or of one capability, or of the ids `held`) that parses."""
    import spec_grammar4
    import spec_language
    import spec_lf
    vocab, out = None, []
    for ident, text in requirement_lines(root, capability, held):
        parsed = spec_language.parse(root, text)
        if parsed.tree is None:
            continue
        vocab = vocab or spec_grammar4.load(root)[0]
        out.append(Line(ident, text, spec_lf.form(vocab, parsed.tree)))
    return out


def compiled(root, capability=None, operation=None):
    """The graph of the context's lines, or of the capability's, or of the graph declared for `operation`: {nodes,
    transitions, gaps}, and with `operation` its `entry`."""
    import domain_model
    model = domain_model.load(root)
    if operation is not None:
        declared(model, operation)
    held = None if operation is None else members(root, operation)
    read = lines(root, capability, held)
    graph = built(model, read, operation)
    if operation is not None:      # r66, r67: the routing decisions of its service held against its members
        import spec_graph_answers
        import spec_graph_routes
        graph["gaps"].update(spec_graph_routes.gaps(root, operation, held))
        nodes = {n["operation"]: n for n in graph["nodes"]}
        graph["gaps"].update(spec_graph_answers.gaps(nodes, read, operation))      # r71, r72
    return graph


def built(model, read, operation=None):
    """The graph of the Lines `read` on the domain model `model`, entered at `operation` when one is named."""
    nodes = {}

    def node(op):
        if op not in nodes:
            nodes[op] = {"operation": op, "outcomes": outcomes(model, op)}
        return op

    transitions = []
    if operation is not None:
        node(operation)
    for line in read:
        for op, _ in line.governs:
            node(op)
        for op in line.requests:
            node(op)
        if line.replied:
            node(line.replied)
        if not line.trigger:
            continue
        leaves = line.governs[0][0] if line.governs else line.replied
        held = {"outcome": line.handled(), "reason": line.reason, "precondition": line.while_text()}
        for op in line.requests:     # r65: a request of every thing a fan-out, with its restrictions
            transitions.append({"requirement": line.ident, "leaves": leaves, "reaches": op, "exit": None, **held,
                                "fan-outs": spec_graph_fans.fan_outs(line, op)})
        for _, outcome in (r for r in line.reaches if operation is not None and r[0] == operation):
            transitions.append({"requirement": line.ident, "leaves": leaves, "reaches": None, "exit": outcome, **held,
                                "fan-outs": []})
    graph = {"nodes": list(nodes.values()), "transitions": transitions, "gaps": gaps(nodes, read)}
    if operation is None:
        return graph
    graph["exits"] = [{"operation": operation, "outcome": o} for o in nodes[operation]["outcomes"]]
    graph["gaps"]["unhandled"] = [g for g in graph["gaps"]["unhandled"] if g["operation"] != operation]     # r75
    graph["gaps"]["missing"] = missing(graph["exits"], transitions)
    graph["gaps"]["undeclared"] = undeclared(operation, nodes[operation]["outcomes"], transitions)     # r77
    graph["exits"] += graph["gaps"]["undeclared"]
    return {"entry": operation, **graph}


def missing(exits, transitions):
    """Each exit no transition reaches: a refusal reached on no reason reaches every `refused: <reason>` exit."""
    hit = {t["exit"] for t in transitions if t["exit"]}
    return [x for x in exits if x["outcome"] not in hit and not (REFUSED in hit and x["outcome"].startswith(REFUSED))]


def undeclared(operation, outcomes, transitions):
    """Each outcome a member line reaches that the operation does not have: an exit node of its own, named (r77)."""
    found = dict.fromkeys(t["exit"] for t in transitions if t["exit"] and t["exit"] not in outcomes
                          and not (t["exit"] == REFUSED and any(o.startswith(REFUSED) for o in outcomes)))
    return [{"operation": operation, "outcome": o} for o in found]


def gaps(nodes, read):
    """{unhandled: [{operation, outcome}] each outcome of a node no line's trigger is on, unreached: [operation] each
    operation a line triggered by a service governs that no line's response requests}."""
    handled = set()
    for line in (x for x in read if x.replied and x.outcome):
        held = nodes[line.replied]["outcomes"]
        if line.outcome == REFUSED and not line.reason:
            handled |= {(line.replied, o) for o in held if o.split(":")[0] == REFUSED}
        else:
            handled.add((line.replied, line.handled()))
    unhandled = [{"operation": n["operation"], "outcome": o} for n in nodes.values() for o in n["outcomes"]
                 if (n["operation"], o) not in handled]
    requested = {op for x in read for op in x.requests}
    unreached = []
    for line in read:
        unreached += [op for op, by_service in line.governs if by_service and op not in requested
                      and op not in unreached]
    return {"unhandled": unhandled, "unreached": unreached}
