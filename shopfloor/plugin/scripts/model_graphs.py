"""The graph declarations of the domain model as facts (checking r197, r199, r200; i1260): `graph_decl(D, O)` of each
declaration `graph <service>.<operation>` (domain_model_parse), D naming it by where it is (`<file>:<line>: graph
<service>.<operation>`), so that one operation declared twice is two facts. model.lp reads them beside each group's
`joins(G, O)` (model_spec, its `graph:` line) and each operation the model declares (`operation(O)`,
model_domain_lines): v_graph_undeclared, v_graph_twice and v_graph_no_operation."""


def name(operation, where):
    """The graph declaration as the check names it: where it is and what it declares."""
    return "%s: graph %s" % (where, operation)


def model_facts(model):
    """(`graph_decl`, D, O) of each graph declaration of the model, in file order."""
    return [("graph_decl", name(op, where), op) for op, _module, where in model.declarations]
