"""features/graphs.feature (i1223): the requirement the Givens describe written as the one line of the domain-model
fixture's notebook capability (tests/scripts/fixtures/domain-model/: the notes service), `spec compile --json` run on
it (with `--capability notebook`, with `--Mermaid-format`), and the graph it returned read back.

Each handler takes a step only in a scenario of the graphs capability (`mine`). The Givens are kept (`world`) and the
line built at the When (`line`): an operation the requirement governs is `notes.add` (said "the person adds a note",
or "the notes service adds a note" when a service triggers the requirement), one it requests `notes.file` ("the notes
service shall file the note"), its replied operation `notes.add` ("the notes service completes the request to add a
note", a refusal "with the `no text` reason" when it has a replied reason, the outcome `done` when it handles one),
its precondition "a note carries a tag" (also when the requirement has a shared referent, the note both its
precondition and its trigger name); a line that reaches an outcome completes the request it governs ("the notes
service shall complete the request to add the note"). An operation's outcomes are bound in the order the Givens name them to the
ones the model declares; one it does not have is `returned`. With no requirement named the fixture's lines are kept.
A requirement whose Givens name a fan-out files every note, with a "whose" clause of each restriction named (r65).
The Thens bind a graph node or transition to the one the graph holds for its operation or requirement."""
import json
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
CAPABILITY = "notebook"
GOVERNED, REQUESTED = "notes.add", "notes.file"
OUTCOMES = {"notes.add": ["done", "refused: no text"], "notes.file": ["done", "refused: not a draft note"]}
LACKED = "returned"
WHOSE = [("priority", "`high`"), ("status", "`draft`")]     # a fan-out's restrictions, of a note's two attributes
REASON, PRECONDITION = "no text", "a note carries a tag"
NODE = re.compile(r'^(\w+)(\["[^"]*"\]|\(\("[^"]*"\)\))$')
EDGE = re.compile(r'^(\w+) (-->|-\.->)\|"[^"]*"\| (\w+)$')
STYLE = re.compile(r"^(classDef \w+ .+|class [\w,]+ \w+)$")


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "graphs"


def world(step):
    return step.context.setdefault("graphs", {"kinds": {}, "facts": [], "bound": {}})


@W.local("GivenK")
def given_thing(step):
    if not mine(step):
        return False
    world(step)["kinds"][step.names[0]] = step.kind
    return None


@W.local("GivenDoes")
def given_fact(step):
    """`the requirement r1 requests the operation o1`, `no requirement handles the operation outcome o2`, ..."""
    if not mine(step):
        return False
    subject = None if step.subject.startswith("no ") else step.names[0]
    world(step)["facts"].append((subject, step.term, step.names[-1], True))
    return None


@W.local("GivenDoesNot")
def given_not(step):
    if not mine(step):
        return False
    world(step)["facts"].append((step.names[0], step.term, step.names[1], False))
    return None


def said(w, term, kind=None):
    """The objects of the facts of `term` on the requirement, of the kind `kind`."""
    return [o for s, t, o, pos in w["facts"] if pos and s is not None and t == term
            and w["kinds"].get(s) == "requirement" and (kind is None or w["kinds"].get(o) == kind)]


def line(w):
    """The requirement's line the Givens describe, binding each operation, outcome, reason and precondition named."""
    bound = w["bound"]
    by_service = any(t == "trigger" and w["kinds"].get(s) == "service" for s, t, _, _ in w["facts"])
    replied, reasoned = said(w, "has", "replied operation"), said(w, "has", "replied reason")
    handles = said(w, "handle")
    note = "the note" if said(w, "has", "precondition") or said(w, "has", "shared referent") else "a note"
    if replied or reasoned or handles:
        bound.update({r: GOVERNED for r in replied})
        bound.update({r: REASON for r in reasoned})
        bound.update({o: "done" for o in handles})
        trigger = ("if the notes service refuses the request to add %s with the `%s` reason, then" % (note, REASON)
                   if reasoned else "when the notes service completes the request to add %s," % note)
    else:
        trigger = "when %s adds %s," % ("the notes service" if by_service else "the person", note)
    bound.update({o: GOVERNED for o in said(w, "govern")})
    requests = said(w, "request")
    bound.update({o: REQUESTED for o in requests})
    lacked = {o for s, t, o, pos in w["facts"] if t == "has" and not pos and w["kinds"].get(o) == "operation outcome"}
    reply = "return" if set(said(w, "reach")) & lacked else "complete"     # r77: an outcome its operation lacks
    response = ("the notes service shall file the note" if requests else "the notes service shall keep the note"
                if replied or reasoned or handles else "the notes service shall %s the request to add the note" % reply
                if said(w, "reach") else "the notes service shall complete the request")
    fans = [n for n, k in w["kinds"].items() if k == "restriction"]
    if "fan-out" in w["kinds"].values():     # r65: a request of every note, one "whose" clause of each restriction
        bound.update(zip(fans, WHOSE))
        response = "the notes service shall file every note %s" % " and ".join(
            "whose %s is %s" % pair for pair in WHOSE[:max(1, len(fans))])
    for p in said(w, "has", "precondition"):
        bound[p] = PRECONDITION
    text = "%s %s." % (trigger, response)
    text = "While %s, %s" % (PRECONDITION, text) if note == "the note" else text[0].upper() + text[1:]
    return text


def outcomes(w):
    """Each operation outcome named bound to one its operation has (in order) or lacks."""
    bound, at = w["bound"], {}
    for s, t, o, pos in w["facts"]:
        if t == "has" and w["kinds"].get(o) == "operation outcome" and s in bound:
            if pos:
                bound[o] = OUTCOMES[bound[s]][at.setdefault(s, 0)]
                at[s] += 1
            else:
                bound[o] = LACKED
            w.setdefault("of", {})[o] = bound[s]


def build(step):
    """The fixture's spec in the repository, its notebook capability holding the one line the Givens describe."""
    w, lay = world(step), layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    if "requirement" not in w["kinds"].values():
        return
    text = line(w)
    outcomes(w)
    path = lay.capability(CAPABILITY)
    head = path.read_text().split("## Behaviour")[0]
    path.write_text(head + "## Behaviour\n\n### [g1] The line of the scenario\n- [r1] %s\n" % text)
    w["line"] = text


@W.local("WhenRuns")
def compiles(step):
    """`spec compile`, with the capability c1 `--capability notebook`, with the Mermaid format `--Mermaid-format`."""
    if not mine(step):
        return False
    build(step)
    args = ["compile", "--json"]
    if any(k == "capability" for k in world(step)["kinds"].values()):
        args += ["--capability", CAPABILITY]
    steps = sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps
    if any(s.name.endswith(" with the Mermaid format") for s in steps):
        args.append("--Mermaid-format")
    step.context["result"] = done = step.run("spec", *args)
    world(step)["envelope"] = json.loads(done.stdout)
    return None


def graph(step):
    envelope = world(step)["envelope"]
    assert envelope["outcome"] == "returned", (world(step).get("line"), envelope)
    return envelope["content"]


@W.local("ThenPrints")
def returns(step):
    """The specification service returns the graph g1."""
    if not mine(step):
        return False
    graph(step)
    return None


def node(step, name):
    found = [n for n in graph(step)["nodes"] if n["operation"] == world(step)["bound"].get(name)]
    assert found, ("no node bound to %s" % name, world(step)["bound"], graph(step)["nodes"])
    return found[0]


def transition(step, name):
    w = world(step)
    found = [t for t in graph(step)["transitions"] if t["requirement"] == w["bound"].get(name)]
    assert found, ("no transition bound to %s" % name, w.get("line"), graph(step)["transitions"])
    return found[0]


def thing(step, name):
    return {"graph node": node, "graph transition": transition}[world(step)["kinds"].get(name, "graph node")](step,
                                                                                                         name)


@W.local("ThenDoes")
def graph_then(step):
    if not mine(step):
        return False
    w = world(step)
    subject, obj = (step.names + [None])[:2]
    if step.term == "for":     # the graph node g1 is for the operation o1; the graph transition g1 for r1
        target = "%s#r1" % CAPABILITY if w["kinds"].get(obj) == "requirement" else w["bound"][obj]
        w["bound"][subject] = target
        w["kinds"].setdefault(subject, "graph transition" if target.startswith(CAPABILITY) else "graph node")
        thing(step, subject)
    elif step.term == "holds" and w["kinds"].get(subject) == "graph":
        thing(step, obj)
    elif step.term == "holds" and "fan-out" in (w["kinds"].get(subject), w["kinds"].get(obj)):
        fanned(step, subject, obj)
    elif step.term == "holds":
        held(step, subject, obj, True)
    elif step.term in ("leave", "reach"):
        found = transition(step, subject)
        key = {"leave": "leaves", "reach": "reaches"}[step.term]
        assert found[key] == w["bound"][obj], (found, w["bound"])
    elif step.term == "name":
        named(step, step.names[-1])
    elif step.term == "conform":
        conforms(graph(step))
    else:
        return False
    return None


@W.local("ThenDoesNot")
def graph_then_not(step):
    if not mine(step) or step.term != "holds":
        return False
    held(step, step.names[0], step.names[1], False)
    return None


def held(step, subject, obj, positive):
    """A node holds an operation outcome; a transition its outcome, its replied reason, its precondition."""
    w = world(step)
    value = w["bound"][obj]
    if w["kinds"].get(subject) == "graph transition":
        found = transition(step, subject)
        key = {"operation outcome": "outcome", "replied reason": "reason", "precondition": "precondition"}[
            w["kinds"][obj]]
        assert (found[key] == value) == positive, (found, value)
    else:
        found = node(step, subject)
        assert (value in found["outcomes"]) == positive, (found, value)


def fanned(step, subject, obj):
    """The graph transition g3 holds the fan-out f1: its fan-out over every note, f1 bound to it; the fan-out f1 holds
    the restriction r2: the condition `<attribute>(x) = <value>` of the "whose" clause r2 was written as (r65)."""
    w = world(step)
    if w["kinds"].get(subject) == "graph transition":
        found = [f for f in transition(step, subject).get("fan-outs") or [] if f["kind"] == "note"]
        assert found, (w.get("line"), transition(step, subject))
        w["bound"][obj] = found[0]
        return
    fan = w["bound"].get(subject) or next((f for t in graph(step)["transitions"] for f in t.get("fan-outs") or []),
                                          None)
    attribute, value = w["bound"][obj]
    want = re.compile(r"^%s\(%s\) = %s$" % (attribute, re.escape(fan["ref"]), re.escape(value)) if fan else "")
    assert fan and any(want.match(r) for r in fan.get("restrictions") or []), (w.get("line"), fan)


def named(step, name):
    """The notices name the operation outcome (`<operation>: <outcome>`) or the operation."""
    w = world(step)
    names = [n for notice in w["envelope"]["notices"] for n in notice["names"]]
    if w["kinds"].get(name) == "operation outcome":
        operation = w.get("of", {}).get(name) or next(s for s, t, o, _ in w["facts"] if o == name and t == "has")
        want = "%s: %s" % (operation, w["bound"][name])
    else:
        want = w["bound"][name]
    assert want in names, (want, names, w.get("line"))


def conforms(text):
    """A Mermaid flowchart: `flowchart <direction>`, then node shapes, edges between nodes it defines and class lines."""
    lines = text.rstrip("\n").split("\n")
    assert re.match(r"^flowchart (TD|TB|LR|RL|BT)$", lines[0]), lines[0]
    defined, edges = set(), []
    for raw in lines[1:]:
        item = raw.strip()
        if NODE.match(item):
            defined.add(NODE.match(item).group(1))
        elif EDGE.match(item):
            edges.append(EDGE.match(item).group(1, 3))
        else:
            assert STYLE.match(item), "not a Mermaid flowchart line: %r" % raw
    assert edges, text
    assert all(a in defined and b in defined for a, b in edges), (edges, defined)
