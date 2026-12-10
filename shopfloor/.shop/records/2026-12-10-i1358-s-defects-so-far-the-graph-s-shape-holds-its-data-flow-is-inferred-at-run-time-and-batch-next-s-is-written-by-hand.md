---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1358-s-defects-so-far-the-graph-s-shape-holds-its-data-flow-is-inferred-at-run-time-and-batch-next-s-is-written-by-hand
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1358's defects so far: the graph's shape holds, its data flow is inferred at run time and batch_next's is written by hand

The person asked (2026-12-10), while i1358's simulation was running, whether its defects show the wrong approach to LangGraph, whether they are defects of the graph's definition, and why the workflow version (workflows/batch.js over `work batch advance` / `work batch next`) never met them. This is read from the spike clone's commits (D1-D21 so far); the spike's own report is still to come, and D4, D10, D12, D13, D15 have no commit to read.

## Where the defects are

| Kind | Defects | Where fixed |
|---|---|---|
| What a node is handed: which object or value a transition or fan-out binds to the node it reaches | D1, D2, D6, D8, D16, D18, D19, D20 | spec_program_runtime, _nodes, _fans, _inherits, a new _witness (48 lines evaluating a line's condition for witnesses) |
| How a branch ends or a script's outcome is taken | D3, D5, D14 | spec_program_runtime, _nodes |
| What a read returns of the shop's state | D7, D17 | spec_program_runtime, batch_read_form |
| A binding the adapter contract lacks | D11 | spec/adapters/cli.toml, spec/modules/execution.md |
| A command refusing a state the graph reaches | D21 (work batch done on a repaired done task) | batch_tasks |
| A test | D9 | test_hooks |

The graph's shape (its nodes, outcomes and transitions) held: path 1 ran build, submit, review and merge with no defect of the shape. Only D11 is in a definition file. Most of the defects are in one place: the runtime working out, from a line's logical form, what to hand the next node.

## Why the workflow version never met them

batch_next.py answers the same question in hand-written Python, from the batch's state read whole on every poll: `fix task` over every task of the later conflicting item with the files and the earlier's merge branch (`_conflict`, r311), every done task holding an uncited commit with its kept change (`_uncited`, r310), every open fix-now finding no commit cites (r312). Each of those queries was written for its one line and run by its scenarios on a real batch. The workflow passes nothing along an edge: every step starts from the batch id and the shop's own state.

The LangGraph program instead carries objects along its edges and derives each binding at run time by evaluating the line's logic (referents, `every` boxes, `of` relations, witnesses) over the objects its reads returned. That is a general query engine over the lines' logical forms, grown one line shape at a time; each new shape a path reaches (a fan-out scoped by a condition's referent, a parameter read off an owner's attribute, a forward to another kind) is a new case it has not met. That is the defect class, and it is not LangGraph's: barely any defect touches LangGraph itself (D16, what a Send carries, is the nearest).

## Reading

The approach to LangGraph is not wrong as an orchestrator; the approach to data flow is. The lines say control flow well and leave data flow implicit, and the runtime infers it. Two ways on:

- (a) State-centric graph: edges carry only the batch id; each node reads the shop for what it needs, as batch_next does; a fan-out's targets come from a shop read (each kept query of batch_next exposed as a read binding) rather than from evaluating the line's logic in the runtime. The graph stays compiled from the lines' control flow; the binding inference (_inherits, _fans, _witness, much of _nodes) goes. Most of D1-D20's class goes with it.
- (b) Keep inferring data flow from the lines, and simulate in memory (i1360's first layer) to find every binding shape before real runs.

(a) moves data flow out of the lines into the shop's commands, which narrows epic-2's goal (the execution graph compiled from requirement lines) to the control flow; that is the person's decision.
