"""The graph declarations of the domain model as facts (checking r197, r199, r200; i1260): `graph_decl(D, O)` of each
declaration `graph <service>.<operation>` (domain_model_parse), D naming it by where it is (`<file>:<line>: graph
<service>.<operation>`), so that one operation declared twice is two facts. model.lp reads them beside each group's
`joins(G, O)` (model_spec, its `graph:` line) and each operation the model declares (`operation(O)`,
model_domain_lines): v_graph_undeclared, v_graph_twice and v_graph_no_operation.

The node bindings of the graph adapter contract `spec/adapters/graph.toml` (langgraph_target's) as facts too (checking
r201-r203, i1413): `node_binding(B, O)` of each, B naming it by where it is (`<path>:<line>: node <operation>`). model.lp
reads them beside each member requirement's requests (`member_of`, `joins`, `requester`, `asks`): v_graph_unbound (an
operation a graph's member line requests, with no graph declaration of its own and no node binding),
v_graph_binding_no_operation and v_graph_binding_unrequested. A contract out of its form gives none: the compile
refuses it, naming its line."""
from plumbing.shop_refused import Refused


def name(operation, where):
    """The graph declaration as the check names it: where it is and what it declares."""
    return "%s: graph %s" % (where, operation)


def model_facts(model):
    """(`graph_decl`, D, O) of each graph declaration of the model, in file order."""
    return [("graph_decl", name(op, where), op) for op, _module, where in model.declarations]


def binding_facts(root):
    """(`node_binding`, B, O) of each node binding of the context's graph adapter contract, in file order."""
    import langgraph_target
    from plumbing import layout
    try:
        nodes = langgraph_target.contract(root)["nodes"]
    except Refused:
        return []
    lay = layout.located(root)
    path = lay.adapter_contracts / langgraph_target.CONTRACT
    lines = path.read_text().splitlines() if nodes else []
    return [("node_binding", "%s:%d: node %s" % (lay.relative(path), langgraph_target.at(lines, "nodes", op), op), op)
            for op in nodes]
