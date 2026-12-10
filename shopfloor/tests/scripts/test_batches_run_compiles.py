"""batches.run compiles from this context's own spec (i1332): with the graph target, and with the langgraph target
on a graph adapter contract fixture that binds every node of its graph and every read its conditions need, so a
batches line that breaks the run's graph (as r289 and r290 did, sharing a task that batches.run does not take)
fails the batch that writes it. A shared referent of a kind batches.run takes is bound to what the run's request
names; one of a kind it does not take, the task, its transition inherits from the node it leaves (graphs r64)."""
import spec_graph
import spec_graph_taken
import spec_program
import spec_program_source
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


def kinds(box):
    yield from (r["kind"] for r in box["refs"])
    for x in [*box["body"], *([box["scope"]] if box["scope"] else [])]:
        yield from kinds(x) if "op" in x else ()


def contract(root, graph):
    """A graph adapter contract binding each node of `graph` but its entry to a script command, and a read of each
    kind its member lines' While clauses name, supplying each model attribute they refer to."""
    import spec_grammar4
    phrases = spec_program.relations(spec_grammar4.load(root)[0])
    supplies = {}
    for line in spec_graph.lines(root, None, spec_graph.members(root, OPERATION)):
        if line.condition is None:
            continue
        held = spec_program.condition(line.condition, phrases)
        for kind in kinds(held["logic"]):
            supplies.setdefault(kind, [])
        for attribute in held["reads"]:
            supplies.setdefault(attribute.split(".")[0], []).append(attribute)
    text = "".join('[nodes."%s"]\ncommand = "work %s"\n' % (n["operation"], n["operation"].replace(".", " "))
                   for n in graph["nodes"] if n["operation"] != OPERATION)
    for kind, said in supplies.items():
        listed = ", ".join('"%s"' % a for a in dict.fromkeys(said or ["%s.id" % kind]))
        text += '[reads."%s"]\noperation = "batches.monitor"\ncommand = "work batch monitor"\nsupplies = [%s]\n' % (
            kind, listed)
    return text


def test_batches_run_compiles_with_the_graph_target(tmp_path):
    lay = context(tmp_path)
    graph = spec_graph.compiled(lay.folder, operation=OPERATION)
    assert graph["entry"] == OPERATION and graph["transitions"], graph
    inherited = [t for t in graph["transitions"] if t["inherits"]]
    assert inherited and all(r["kind"] == "task" for t in inherited for r in t["inherits"]), inherited


def test_batches_run_compiles_with_the_langgraph_target(tmp_path):
    import domain_model
    lay = context(tmp_path)
    graph = spec_graph.compiled(lay.folder, operation=OPERATION)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / spec_program.CONTRACT).write_text(contract(lay.folder, graph))
    program = spec_program.program(lay.folder, OPERATION)
    model = domain_model.load(lay.folder)
    assert program["entry"] == OPERATION and program["transitions"], program
    for t in program["transitions"]:      # what the run's request names, else inherited from the node it leaves
        assert all(spec_graph_taken.takes(model, OPERATION, b["kind"]) for b in t["binds"]), t
        assert not any(spec_graph_taken.takes(model, OPERATION, b["kind"]) for b in t.get("inherits") or []), t
    compile(spec_program_source.source(lay.folder, program), OPERATION, "exec")


def test_batches_run_holds_its_repair_and_correct_transitions_with_their_fan_outs(tmp_path):
    """r341 and r312 (i1342, i1381, i1361) repair and correct inside batches.run, each fanned out over what its agent
    acts on; r342 repairs the one task whose own kept change cites no item, no fan-out of its line."""
    graph = spec_graph.compiled(context(tmp_path).folder, operation=OPERATION)
    taken = {t["requirement"]: t for t in graph["transitions"]}
    assert taken["batches#r342"]["reaches"] == "implementers.repair", taken.get("batches#r342")
    for rid, reaches in (("r341", "implementers.repair"), ("r312", "implementers.correct")):
        assert "batches#" + rid in taken, sorted(taken)
        assert taken["batches#" + rid]["reaches"] == reaches and taken["batches#" + rid]["fan-outs"], taken["batches#" + rid]
