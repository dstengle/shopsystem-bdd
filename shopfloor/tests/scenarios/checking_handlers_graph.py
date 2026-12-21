"""Handlers of checking's scenarios of graph declarations and the groups that join them (r197, r199, r200; i1260),
each a `work_queue_world.local` that takes only a step of a scenario of one of their groups (`mine`). The world is
the domain-model fixture's spec (tests/scripts/fixtures/domain-model/: the notes service), written at the When with
the group's graph lines (`WORLDS`): in g197 the notebook's group g1 (the requirement group r1) joins `notes.add`
(the operation o1) by its `graph:` line, and no element declares that operation's graph; in g199 the notes module
declares the graph of `notes.add` twice (the graph declarations g1 and g2); in g200 it declares the graph of
`notes.shelve` (g1), an operation the notes service does not declare (o1).

The Givens say only what the world is; the When runs `spec check`; the Thens read its exit and the rows it printed
under the group's rule (`RULES`): each thing named, bound by `NAMES`, is in one of its rows."""
import shutil
import sys
from pathlib import Path

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
CAPABILITY, HEADING, FENCE = "notebook", "### [r1] A note added is filed\n", "```model\n"
DECLARED, UNDECLARED = "notes.add", "notes.shelve"
DECLARATION = "g%d" % 1     # the step's graph declaration g1, a name the groups upgrade leaves (i1776)
RULES = {"r197": "v_graph_undeclared", "r199": "v_graph_twice", "r200": "v_graph_no_operation"}
NAMES = {"r197": {"r1": "%s#r1" % CAPABILITY, "o1": DECLARED},
         "r199": {"o1": DECLARED},
         "r200": {DECLARATION: "graph %s" % UNDECLARED, "o1": UNDECLARED}}
WORLDS = {"r197": ((), (DECLARED,)), "r199": ((DECLARED, DECLARED), ()), "r200": ((UNDECLARED,), ())}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or Path(found.feature.filename).stem != "checking":
        return None
    return next((t for t in found.tags if t in RULES), None)


def given(step):
    """Each Given of the groups: the world the When writes says it."""
    if group(step) is None:
        return False
    step.context["graph"] = group(step)


def build(step, declared, joined):
    """The fixture's spec; each of `declared` a `graph <op>` element of the notes module, each of `joined` on the
    notebook's group g1's `graph:` line."""
    import spec_modules
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    assert FENCE in model.read_text(), model.read_text()
    model.write_text(model.read_text().replace(FENCE, FENCE + "".join("graph %s\n" % op for op in declared), 1))
    path = lay.capability(CAPABILITY)
    assert HEADING in path.read_text(), path.read_text()
    if joined:
        path.write_text(path.read_text().replace(HEADING, HEADING + "graph: %s\n" % ", ".join(joined)))


def runs(step):
    if group(step) is None or step.term != "`spec check`":
        return False
    build(step, *WORLDS[group(step)])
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
    """`the specification service names the requirement group r1` (and the operation o1, the graph declaration g1):
    the row under the rule holds what the name is bound to."""
    if not ran(step) or step.term not in ("name", "names"):
        return False
    wanted = NAMES[group(step)][step.names[-1]]
    assert any(wanted in row for row in rows(step)), (wanted, step.context["result"].stdout)


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_fails)
W.local("ThenDoes")(then_names)
