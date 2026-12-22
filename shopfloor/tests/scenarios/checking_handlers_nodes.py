"""Handlers of checking's scenarios of the graph adapter contract's node bindings (r201-r203, r261-r263; i1413), each a
`work_queue_world.local` that takes only a step of a scenario of one of their groups (`mine`). The world is the
domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service), written at the When
(`WORLDS`): in g201 the notes module declares the graph of `notes.add`, the notebook's group g1 joins it and its r1
(the requirement r1) requests `notes.file` (the operation o1) in its response, with no graph adapter contract; in g202
the contract `spec/adapters/graph.toml` (the adapter contract a1) binds `notes.shelve` (the node binding n1, the
operation o1), an operation the notes service does not declare; in g203 it binds `notes.archive`, which no graph's
member requirement requests.

Of a node binding's run endings (r261-r263; i1841) the graph of `notes.add` is joined as in g201 and the contract binds
`notes.file` (o1), which can refuse with `not a draft note` (the replied reason), a reason no member line handles: in
r261 with no run ending, in r262 with a run ending that says why, in r263 with one that does not (`ENDINGS`).

The Givens say only what the world is; the When runs `spec check`; the Thens read its exit and the rows it printed
under the group's rule (`RULES`): each thing named, bound by `NAMES`, is in one of its rows, and a thing not named in
none of the lines it printed."""
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
RULES = {"r201": "v_graph_unbound", "r202": "v_graph_binding_no_operation", "r203": "v_graph_binding_unrequested",
         "r261": "v_graph_reason_unrouted", "r262": "v_graph_reason_unrouted", "r263": "v_graph_ending_unexplained"}
REASON = "not a draft note"     # what the notes service can refuse to file a note with
NAMES = {"r201": {"o1": "notes.file"},
         "r202": {"n1": "node notes.shelve", "o1": "notes.shelve"},
         "r203": {"n1": "node notes.archive"},
         "r261": {"o1": "notes.file", "r2": REASON},
         "r262": {"r1": REASON},
         "r263": {"o1": "notes.file", "r2": REASON}}
GRAPHED = (("notes.add",), ("notes.add",), ("notes.file",))
WORLDS = {"r201": (("notes.add",), ("notes.add",), ()),
          "r202": ((), (), ("notes.shelve",)),
          "r203": ((), (), ("notes.archive",)),
          "r261": GRAPHED, "r262": GRAPHED, "r263": GRAPHED}
ENDINGS = {"r262": "the person files the note again", "r263": ""}     # the ending rationale of the one run ending


def graph():
    """checking_handlers_graph, loaded beside this module: its fixture build and its rows of a rule."""
    return next(m for m in list(sys.modules.values()) if isinstance(getattr(m, "RULES", None), dict)
                and "r199" in m.RULES
                and hasattr(m, "build"))


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in RULES), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    if group(step) is None:
        return False
    step.context["nodes"] = group(step)


def runs(step):
    if group(step) is None or step.term != "`spec check`":
        return False
    declared, joined, bound = WORLDS[group(step)]
    graph().build(step, declared, joined)
    if bound:
        contract = layout.located(step.repo).adapter_contracts / "graph.toml"
        contract.write_text("".join('[nodes."%s"]\ncommand = "notes %s"\n' % (op, op.split(".")[1]) for op in bound))
        if group(step) in ENDINGS:
            step.context["unended"] = step.run("spec", "check")     # the same world before its run ending is written
            contract.write_text(contract.read_text() + '[nodes."%s".endings]\n"%s" = "%s"\n' % (
                bound[0], REASON, ENDINGS[group(step)]))
    step.context["result"] = step.run("spec", "check")


def rows(step):
    """The rows `spec check` printed under the group's rule: the lines indented below its heading."""
    found, inside = [], False
    for line in step.context["result"].stdout.splitlines():
        if not line.startswith(" "):
            inside = line.removeprefix("warning ").split("  ")[0] == RULES[group(step)]
        elif inside:
            found.append(line.strip())
    return found


def ran(step):
    return group(step) is not None and "result" in step.context


def then_fails(step):
    """`the specification service fails this check`: `spec check` exits with an error, one row under the rule."""
    if not ran(step):
        return False
    done = step.context["result"]
    assert done.returncode != 0 and len(rows(step)) == 1, (done.stdout, done.stderr)


def then_names(step):
    """`the specification service names the operation o1` (and the node binding n1): the row under the rule holds
    what the name is bound to."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    wanted = NAMES[group(step)][step.names[-1]]
    assert any(wanted in row for row in rows(step)), (wanted, step.context["result"].stdout)


def then_names_not(step):
    """`the specification service does not name the replied reason r1`: no line the check printed holds the reason,
    which it names in the same world with no run ending."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    done, before = step.context["result"], step.context["unended"]
    reason = NAMES[group(step)][step.names[-1]]
    assert reason in before.stdout, (before.stdout, before.stderr)
    assert "violations," in done.stdout and reason not in done.stdout, (done.stdout, done.stderr)


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
W.local("ThenDoesNot")(then_names_not)
