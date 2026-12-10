"""batches.run compiles from this context's own spec (i1332): with the graph target, and with the langgraph target
on a graph adapter contract fixture that binds every node of its graph, so a batches line that breaks the run's graph
fails the batch that writes it. The langgraph target's program is wiring only (decision 0193, i1383): a node per
operation, the route command of the batches service, the batch the run takes, and no transition nor condition."""
import langgraph_source
import langgraph_target
import spec_graph
from plumbing import layout, plugin_home

OPERATION = "batches.run"


def context(tmp_path):
    """A copy of this context's spec, its layout file with it, and a stand-in of the program the CLI adapter contract
    binds the batches service's route operation to, listing a routing decision of every member line of batches.run
    (graphs r66-r69, i1382), so the compile reports no routing gap and the langgraph target writes the graph."""
    import json

    import adapter_cli
    layout.located(plugin_home.PLACE).copy_spec(tmp_path)
    lay = layout.located(tmp_path)
    contract = adapter_cli.read(lay.folder)
    program = lay.folder / contract.programs[contract.operations["batches.route"].command.split()[0]]
    listed = [{"decision": "route_%s" % m.split("#")[-1], "line": m} for m in sorted(spec_graph.members(lay.folder,
                                                                                                         OPERATION))]
    program.parent.mkdir(parents=True, exist_ok=True)
    program.write_text("print(%r)\n" % json.dumps({"outcome": "returned", "content": listed}))
    return lay


def contract(graph):
    """A graph adapter contract binding each node of `graph` but its entry to a script command."""
    return "".join('[nodes."%s"]\ncommand = "work %s"\n' % (n["operation"], n["operation"].replace(".", " "))
                   for n in graph["nodes"] if n["operation"] != OPERATION)


def test_batches_run_compiles_with_the_graph_target(tmp_path):
    lay = context(tmp_path)
    graph = spec_graph.compiled(lay.folder, operation=OPERATION)
    assert graph["entry"] == OPERATION and graph["transitions"], graph
    assert not any("inherits" in t for t in graph["transitions"]), graph["transitions"]     # graphs r64 retired


def test_batches_run_compiles_with_the_langgraph_target(tmp_path):
    lay = context(tmp_path)
    graph = spec_graph.compiled(lay.folder, operation=OPERATION)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(contract(graph))
    program = langgraph_target.program(lay.folder, OPERATION)
    assert program["entry"] == OPERATION and sorted(program) == ["entry", "nodes", "route", "takes"], program
    assert {n["operation"] for n in program["nodes"]} == {n["operation"] for n in graph["nodes"]}
    assert program["route"]["command"] == "work batch route" and "--task" in program["route"]["options"]
    assert [p["name"] for p in program["takes"]] == ["batch"], program["takes"]
    compile(langgraph_source.source(lay.folder, program), OPERATION, "exec")


def test_batches_run_holds_its_repair_and_correct_transitions_with_their_fan_outs(tmp_path):
    """r341 and r312 (i1342, i1381, i1361) repair and correct inside batches.run, each fanned out over what its agent
    acts on; r342 repairs the one task whose own kept change cites no item, no fan-out of its line."""
    graph = spec_graph.compiled(context(tmp_path).folder, operation=OPERATION)
    taken = {t["requirement"]: t for t in graph["transitions"]}
    assert taken["batches#r342"]["reaches"] == "implementers.repair", taken.get("batches#r342")
    for rid, reaches in (("r341", "implementers.repair"), ("r312", "implementers.correct")):
        assert "batches#" + rid in taken, sorted(taken)
        assert taken["batches#" + rid]["reaches"] == reaches and taken["batches#" + rid]["fan-outs"], taken["batches#" + rid]
