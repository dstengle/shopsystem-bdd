---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-289/review-1
kind: review
batch: batch-289
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/311
head: 784742c33dedff6f1bd5da170468686aac6bf668
range: d6118b555ed86da572d08bd0a60e59099c7f492d..784742c33dedff6f1bd5da170468686aac6bf668
result: clean
---

# batch-289 review 1

## Verdict

The batch builds all five lines of i1256 (graphs#r22-r26). Each line has a generated scenario and a handler, and no test is removed or weakened. All five checks in the brief passed at Head, and so did the code-map rows and the size limit. Nothing needs fixing before the merge; there are three observations.

## Findings

### f1 Minor observation: a graph declaration made twice, or naming an operation no service declares, goes unreported
- item: i1256
- where: plugin/scripts/domain_model.py:178
`model.graphs.update(...)` keys the declarations by operation, so a second `graph notes.add` silently replaces the first. Unlike a second object, service or actor, it never reaches `model.twice`. `domain_model_check.problems` also does not check that a `graph <service>.<operation>` names an operation the model declares. Then `shop spec compile --operation` accepts that declaration and returns an entry node with no outcomes. No line of this batch names either case; i1260 covers the matching check on a group's `graph:` line. To reproduce: put `graph notes.nope` in a module's model block. `shop spec check` reports nothing, and `shop spec compile --operation notes.nope` returns an entry node with `no outcome`.

### f2 Minor observation: `--operation` is silently ignored with `--target gherkin`
- item: i1256
- where: plugin/scripts/spec_graph_render.py:120
`cmd` returns `TARGETS[args.target](root, args)` before `args.operation` is read. So `shop spec compile --target gherkin --operation notes.add` writes every capability's feature. It does not refuse, and it does not narrow the output to the graph's members. No line names this combination today.

### f3 Minor observation: `lone` now treats `graph ` lines in an item's model block as one-line elements
- item: i1256
- where: plugin/scripts/backlog_model_elements.py:22
This changes how an item's model block is restated or merged when it holds a `graph <service>.<operation>` line. It follows from the new model element, but no line of the batch asks for it, and no test in the change covers it. I looked for one in the diff and found none.
