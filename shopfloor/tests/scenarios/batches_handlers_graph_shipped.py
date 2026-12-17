"""Handlers of the graph a batch run is run on (batches r473-r475, i1546), first in their keys'
chains; the world, the When and the other Thens are batches_handlers_graph_run's. Where the specification holds no
graph declaration of the operation, the repository is a user's of the plugin: the domain-model fixture's specification,
which declares no graph, has no graph adapter contract and whose CLI adapter contract names none of the plugin's
programs, with no plugin in the repository. The graph the plugin ships is the one it ships, batches.run's."""
import json
import sys

import agent_models
import domain_model
import langgraph_target
from plumbing import layout, plugin_home

G = next(m for m in list(sys.modules.values())
         if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_graph_run.py"))
OPERATION = "batches.run"
USERS = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")


@G.first("GivenK", "shipped graph")
@G.first("GivenK", "operation")
@G.first("GivenK", "graph declaration")
@G.first("GivenDoes", "for")
@G.first("GivenDoes", "holds")
@G.first("GivenDoes", "exist")
def given_graph(step):
    """The operation o1 is batches.run and the shipped graph s1 the plugin's own of it; `this specification holds the
    graph declaration g1`: this context's own does; `no graph declaration in this specification is for the operation
    o1`: the user's specification holds none."""
    if not G.mine(step):
        return False
    if step.text.startswith("no graph declaration"):
        assert OPERATION not in domain_model.load(USERS.folder).graphs, step.text
        G.world(step)["spec"] = USERS
    elif step.text.startswith("this specification holds"):
        assert OPERATION in domain_model.load(plugin_home.PLACE).graphs, step.text
    elif step.term == "exist":
        assert json.loads(plugin_home.graph(OPERATION).read_text())["entry"] == OPERATION, step.text
    return None


@G.first("ThenDoes", "has")
def has_run(step):
    """`the shipped graph s1 has the graph run g1`: the run names it, and the program run holds the nodes, the route
    and the things taken of the graph the plugin ships, none compiled, its agent nodes settled by the repository's
    settings file (i1724). It took the batch by the plugin's own programs to the end the stand-in agents give it: a
    building one refused for its failed build, one in review done."""
    if not G.mine(step) or step.names[0] != "s1":
        return False
    [ran], program = G._runs(step), G._graph(step)
    assert "compiled graph" not in ran and ran["shipped graph"] == program.name, (step.text, ran)
    held = json.dumps(langgraph_target.settled(json.loads(plugin_home.graph(OPERATION).read_text()),
                                               agent_models.read(step.repo)))
    assert "GRAPH = json.loads(%r)\n" % held in program.read_text(), step.text
    ended = ("done", None) if G.world(step)["status"] == "in-review" else ("refused", G.FAILURE)
    assert (ran["outcome"], ran.get("reason")) == ended, (step.text, ran)
    said = G.world(step)["said"]["content"]
    assert said["shipped graph"] == str(program) and "compiled graph" not in said, (step.text, said)
    return None
