---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-batches-run-as-generated-wiring-over-the-batches-service-s-routing-decisions-decision-0193
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# batches.run as generated wiring over the batches service's routing decisions (decision 0193)

Design for decision 0193, written by a planning agent on 2026-12-10 after i1358's simulation, read-only against main.

## 1. Shape

Routing is per source node, not one route of the whole batch: a whole-batch route is batch_next.pick again, which makes up what the lines leave out (D10, D15, D21). Per node, a routing decision maps one to one onto a transition line: trigger = (node, outcome, reason), While = precondition, response = requests; a line's scenario When is the route call. A precondition may still read the whole batch through the shop (the join lines do).

One command dispatching on --from:

    shop work batch route <batch> --from <service.operation> --outcome <done|refused|returned>
         --reply <file> [--task t | --item i | --finding f] --json
    -> returned {"requests": [{"operation": ..., "task": ..., "file": [...], "branch": ..., "lines": ["batches#r311"]}],
                 "ends": null | {"outcome": "done"|"refused", "reason": ...}}
    -> refused "graph node outcome no graph transition takes"

--reply, not --reason: r259/r262/r270's park asks the implementer's own question (D26); r311 takes the item the refusal names (D20); r310 the kept change it names (D27). `ends`: an exit line (r276, r287) gives the run's outcome (D13).

Code: batch_route.py (command, dispatch, a request checked against its operation's parameters), batch_route_build.py (entry, resume, build, repair, finish, park lines), batch_route_review.py (submit, brief, review, conclude, correct lines), batch_queries.py (_conflict, _uncited, _unfixed, _built, _parked, every task done, moved out of batch_next.py). batch_next.pick calls batch_queries unchanged: the workflow and the graph share every collection query. Each routing function is registered with its requirement id; `work batch route --lines` lists them, so the compile names a member line with no routing decision or a decision with no line.

Scenarios: the batches.run transition lines (r259-r312 with graph: batches.run) move their When from work batch advance to work batch route; advance's own lines r211-r256 keep advance's scenarios while the workflow lives.

Generated program, wiring only: add_node per operation (a service node spells its command from cli.toml's parameters, the request's things and the run's batch; an agent node runs claude -p with graph.toml's grants); one add_conditional_edges per node whose route writes the reply to <run folder>/<n>.json and calls the [route] command of graph.toml; a request naming only the run's things a plain node name (LangGraph merges duplicates of one superstep), every other a Send(op, {request, because: reply}); ends to an exit node setting outcome; a route refusal refuses the run. State: inputs, request and because per Send (branch-local, D28), trace and cost with add reducers, outcome. Joins: the route's precondition returns submit only once every task is done or parked, plus a plain edge; defer=True a backstop to be proven in memory (D8, D15). bad usage fails the node as broken, never routed (D3).

Prompts: the operation's template (graph.toml node binding, copied from batch.js's texts so run 3 compares drivers, not prompts), with the request's things (task, item, branch, files, kept change, finding, question: D19, D26) and `because`, the reply it follows with its errors (D5), carried by the Send (D16). The agent reads its worktree through work batch resume, as batch.js agents do (D4 off the critical path).

D23: to be reproduced on main first; batch_tasks._done compares only the task's own branch, worktree and status, so the spike's cause may be the clone's D21 stand-in. The shop takes two done calls on one batch at once; the fix is in the shop.

Files: spec_graph.py, spec_graph_render.py stay (gaps load-bearing); spec_graph_fans.py stays for display; spec_graph_taken.py goes with graphs r64; spec_program.py shrinks to contract reading and wiring data; spec_program_flow.py goes; spec_program_prompt.py rewritten; spec_program_runtime.py rewritten (~120 lines: runner, route, build); spec_program_runtime_nodes.py stays (run_script with errors kept, bad usage broken; run_agent; the reviewer's reply kept by operation); spec_program_runtime_compare/_fans/_inherits/_reads.py go; spec_program_source.py stays. Tests test_spec_program_runtime{,_fans,_reads,_state}.py and test_spec_program_cmp2.py go; graph_runner_{handlers,world,programs}.py rewritten around a stub route.

## 2. Lines

graph-runner.md: retire r3, r4, r14, r15 (preconditions), r5, r16, r17 (fan-out ranging), r6 (forwarding), r9, r10 (fan-out refusals), r11 (the question is the route's park request), r13 (unheld). r1+r2 become one: a run requests the routing decision of its node's service with the node, outcome, reason and reply; new: a node run for each request the routing returns, taking the things it names; r7 rewritten: a run whose request lacks a thing of each parameter of its entry operation is refused naming it. r8 kept. New: a routing returning an outcome of the graph's operation ends the run with it (D13); a run whose branches all end with no exit is refused naming the last node runs; a request naming only the run's things is one node run however many return it (D8). Module: run loses "trigger referent the request does not name" and "fan-out with no read object", gains "run ending with no exit".

graphs.md: r60 rewritten (a graph started with the things its entry operation takes); r64 retired. New: a graph compiled for a declaration names each member requirement no routing decision of its service takes, and each routing decision no member requirement holds; the langgraph target refuses to write such a graph.

Adapter spec: retire r9-r13 (read bindings); r6 rewritten (a refused envelope's errors are the node reply's, D5); new: bad usage fails the run as broken (D3); the route command called after each node run; a Send per request naming a thing, carrying its reply; a plain edge for a request of the run's things; an exit sets the outcome. Adapter decisions: 0008 supersedes 0001, 0009 supersedes 0004, 0010 supersedes 0006 (graph.toml [nodes] with prompt, [route], no [reads]), 0007 retired.

Model: execution's batches service gains route(batch, node reply) returned -> every next request | refused: graph node outcome no graph transition takes, in execution's own words (graph-runner imports execution); reviews.conclude(review, batch) and its cli.toml parameter (D11); cli.toml batches.route; vocabulary: routing decision, next request.

## 3. Items, in dependency order

A (i1378): two finishes at once (D23). B: work batch route takes the entry, build, repair, finish and park lines, from queries shared with work batch next. C: route takes the submit, review and correction lines and the run's outcome at an exit; reviews.conclude takes the batch (D11, D13, D18, D19). D: spec compile names a member line no routing decision takes and a decision no line holds; the langgraph target refuses such a graph. The line items i1366-i1373 and i1361 (needing i1279) after B or C; a third refused submit's bound folded into i1361. F (after D): the langgraph target writes wiring only; graph-runner's precondition, fan-out, forwarding and inheriting lines retired (D1-D3, D5-D8, D14, D16, D18, D19, D28). G (after F): the adapter reads nothing for a condition; read bindings and the evaluator go; adapter decisions superseded (absorbs i1348, i1357). H (after F and the line items): the compiled graph run in a test over i1358's seven paths, agents scripted, commands stubbed, route real over a fixture batch. Off the path: I (i1376, i1379), J (i1374). Then i1358 re-run on the real shop, then i1265 run 3, then i1271. Moot: i1280, i1292, i1293, i1347, i1352, i1331, i1346; i1357, i1348 into G. Stay: i1263, i1276, i1279, i1281, i1282, i1354, i1327 (check at F).

## 4. Parity

Run 3 runs when: compile reports no gap on batches.run; every batches.run transition line passes with its When on route and advance's lines on advance; a parity test over fixture states finds route's requests equal to work batch next's step but for differences the new lines make on purpose (changed in batch_next too); H passes all seven paths; the i1358 re-run reaches every path's end with no runtime fix or stand-in; loop bounds and a cost ceiling set. Risks: B, C, F large (C may split by line group); routing doubled while both drivers live (shared queries and the parity test guard it); prompts copied from batch.js; D23 maybe a clone artefact; defer unproven; cost loops with real agents; route latency small but watch i1354.
