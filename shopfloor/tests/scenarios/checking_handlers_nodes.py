"""Handlers of checking's scenarios of the graph adapter contract's node bindings (r201-r203; i1413), each a
`work_queue_world.local` that takes only a step of a scenario of one of their groups (`mine`). The world is the
domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service), written at the When
(`WORLDS`): in g201 the notes module declares the graph of `notes.add`, the notebook's group g1 joins it and its r1
(the requirement r1) requests `notes.file` (the operation o1) in its response, with no graph adapter contract; in g202
the contract `spec/adapters/graph.toml` (the adapter contract a1) binds `notes.shelve` (the node binding n1, the
operation o1), an operation the notes service does not declare; in g203 it binds `notes.archive`, which no graph's
member requirement requests.

The Givens say only what the world is; the When runs `spec check`; the Thens read its exit and the rows it printed
under the group's rule (`RULES`): each thing named, bound by `NAMES`, is in one of its rows."""
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
RULES = {"g201": "v_graph_unbound", "g202": "v_graph_binding_no_operation", "g203": "v_graph_binding_unrequested"}
NAMES = {"g201": {"o1": "notes.file"},
         "g202": {"n1": "node notes.shelve", "o1": "notes.shelve"},
         "g203": {"n1": "node notes.archive"}}
WORLDS = {"g201": (("notes.add",), ("notes.add",), ()),
          "g202": ((), (), ("notes.shelve",)),
          "g203": ((), (), ("notes.archive",))}


def graph():
    """checking_handlers_graph, loaded beside this module: its fixture build and its rows of a rule."""
    return next(m for m in list(sys.modules.values()) if isinstance(getattr(m, "RULES", None), dict)
                and "g197" in m.RULES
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


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
