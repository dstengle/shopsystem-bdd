---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1408-what-batches-run-gets-from-langgraph-alternative-orchestrators-and-library-and-rpc-adapters
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1408: what batches.run gets from LangGraph, alternative orchestrators, and library and RPC adapters

# i1408: what batches.run gets from LangGraph, alternative orchestrators, and library and RPC adapters

The person asked this in quote-259: "Are we getting any real benefit specifically from langgraph? ... we could be using
any orchestrator that allows cyclic graphs ... we should be able to implement library and rpc adapters with most of the
same code."

**Short answer.** The compiled program gets very little from LangGraph:
- It uses a thin slice of LangGraph: StateGraph, conditional edges, Send, list reducers and a recursion limit.
- It uses none of what makes LangGraph worth its weight: no checkpointer, interrupts, streaming or LangSmith.
- Since decision 0193, every decision is in `work batch route`, and the shop's own files hold the run's state.
- What is left for an orchestrator is a work queue, a pool of node runs and a dedup of joins. A plain loop of about 80
  lines covers it, using the standard library and no dependency. It also removes LangGraph's superstep barrier, which
  costs wall time with real agents.
- Library and RPC adapters are cheap if built as a shim over the CLI adapter's existing `respond` path. They are
  expensive if every handler is first rewritten as a typed core.

## 1. Which LangGraph features the program uses

The compiled program is about 500 lines (i1358 re-run 2: `program.py` 502 lines). LangGraph appears in about 60 of them:
`langgraph_runtime.py` `router` (148-168) and `build` (186-214), and the invoke in `langgraph_source.py:54-55`.

| Feature | Used? | Where | Needed for correctness? |
|---|---|---|---|
| StateGraph over a TypedDict state | yes | runtime:206 | No. It only holds `inputs`, `last`, `runs`, `trace`, `cost`, `exits`, `outcome` |
| Conditional edges | yes, one per node | runtime:213 | No. The router only turns the route command's `requests` into names and Sends. `work batch route` decides everything (batch_route.py:139-168) |
| Send fan-out | yes | runtime:161, 166 | Yes, as a mechanism: one node run per request naming a thing (r18). Any pool does the same |
| Supersteps (bulk-synchronous parallel) | implicitly | how `invoke` runs | **Partly.** See the joins below. Supersteps are also the main cost (see the barrier below) |
| Reducers (`operator.add`; last-wins for `last`) | yes | runtime:199-203 | They collect runs, trace and cost. `last` relies on a LangGraph internal (below) |
| Recursion limit | yes, `--steps 500` | source:55 | A guard against loops; one line in a plain loop |
| Checkpointing / durable resume | **no** | none in plugin/scripts or tests | Not needed. The run's state is the shop's (below) |
| Interrupts / human in the loop | **no** | none | A question parks the item (`work batch park`), so no interrupt is needed |
| Streaming | **no** | `.invoke` only | |
| LangSmith tracing | **no** | none | Not installed and not configured |

LangGraph 1.3.0's own provider contract says the same: `adapters/langgraph/provider/.../langgraph/1.3.0/contract.toml`
names only add, connect, compile, invoke and send.

**The joins**
- When both finishes return `batches.submit` in one superstep, LangGraph runs submit once. The record notes this:
  "both finishes' routes returned batches.submit, and one submit ran, since they finished in one superstep."
- The real join is the route's own: `batch_route_build._submit` (183-188) submits only when every task is done.
- So LangGraph only removes a duplicate request in the same step. A loop gets the same by not queueing an own-thing
  request already pending or running.

**The `last` channel**
- It is a last-wins reducer. Each node's router reads `state["last"]`, and that works only because LangGraph hands a
  branch its own node's fresh writes.
- This is a quiet reliance on an internal. A plain loop hands each node run's result straight to its route.

**The superstep barrier is a real cost.**
- i1265 run 2 measured it: "both builds started ... in one superstep, so the step took as long as the slower
  (182.7 s). The two finishes likewise ran side by side from +186.2 s."
- With real agents of uneven length, each task's finish, repair and next build waits for the slowest node of the step.
- An as-completed loop starts each task's next node as soon as its own node ends.
- batch.js has a similar barrier: `await parallel(...)` over every build (batch.js:100, 139, 158) before the next
  advance.

**LangGraph's own overhead.**
- The record measures the program as near nothing: routes take 0.08-0.14 s each and at most 2.1 s a run. All the rest
  is the shop's commands.
- Importing LangGraph takes 0.44 s (measured here).
- LangGraph pulls in langchain-core, langgraph-checkpoint, langgraph-prebuilt, langgraph-sdk, pydantic and xxhash.
  That is about 20 packages in this environment.

**What dropping LangGraph loses.** Nothing the lines need. Two things are lost that the program does not use today:
- LangGraph's ecosystem: LangSmith or Studio traces, a checkpointer, `interrupt`.
- The option to build on those later.

The graph-runner lines (spec/capabilities/graph-runner.md r18-r23) do not mention LangGraph and fit any runtime.

## 2. What is left for an orchestrator, and the alternatives

Since decision 0193, the orchestrator does four things: run node runs (a shop command or `claude -p`), fan out, dedup
joins, and keep each node run's record. Each concern sits here:

- **Routing and decisions:** the shop's (`work batch route`, checked by the lines' scenarios).
- **Persistence and resume:** also the shop's. The batch state lives in `.shop/batches/`, worktrees and branches.
  `work batch run` re-enters a building batch (r325) or one in review (r326). A crashed run is resumed by running the
  program again with the same batch. A checkpointer would duplicate the shop's files and could disagree with them.
- **Telemetry (i1386):** the runtime already keeps each node run with its outcome, reason, cost and the requests it was
  routed to (`runner`, runtime:118-145). It lacks duration and the decision's line. Either is a few fields in any
  runtime. LangSmith would add a hosted trace, but it is a second store outside the shop's measurements.

| | (a) Plain loop over `work batch route` + pool | (b) `work batch advance` + batch.js (today) | (c) Another graph orchestrator or durable-execution engine (Temporal, Prefect/Airflow-style, state-machine libraries) |
|---|---|---|---|
| Parallelism | as-completed, no barrier; threads are enough, since nodes are subprocesses | `parallel()` barrier per step; agents inside Claude Code | engine's (Temporal as-completed; LangGraph-like ones by superstep) |
| Durability / resume after crash | the shop's re-entry (r325/r326) | the same, by re-running advance | engine history; redundant with the shop's files, and it can drift from them |
| Observability | own per-node-run record (i1386), in the shop's measurements | Workflow transcripts; agent tokens visible | engine UI (Temporal Web, Prefect UI) |
| Cost outside agents | none; route 0.1 s/call | a haiku runner agent per advance round (batch.js:83-85) and per conclude (125-127), tokens for each | none per step; but a server or worker to run |
| Dependency weight | stdlib | Claude Code Workflow tool | heavy: a server (Temporal) or a framework plus a database |
| Agents | `claude -p` headless, API-billed, `--setting-sources ""` | session's agents | as (a) |
| Fit to "routing is the shop's" | exact: the route command is the transition function | advance is a second, hand-written router (batch_next) | the routing still runs in the shop; the engine only schedules |

Category (c) brings durability and a UI, and the shop already has the first. Its cost is a server or a framework and a
second source of truth. A small state-machine library adds nothing, because `work batch route` is already the
transition function. Web research was not done; this compares engines by category, from what is generally known of
them.

## 3. Adapters: how CLI-bound the commands are

Measured over `plugin/scripts/*.py` (329 files, 44,890 lines):
- 155 handler functions take an argparse `args`, in 67 files. 57 read it with `getattr(args, ...)`.
- 86 files print, 296 `print(` calls in all.
- Only 16 files return a `Response` themselves.
- 30 files define parsers (`add_parser`). Only one calls `sys.exit`.

The envelope is already port-neutral:
- `plumbing/domain_envelope.Response` says it is "one shape every operation answers with, on every port".
- `adapter_cli_respond.respond` (196) turns any handler into a Response, whether it returns one, prints, or raises
  `Refused`. It captures stdout with `contextlib.redirect_stdout` (213).
- Exit codes are adapter-only (decision 0156).

The CLI binding, then, is the `args` Namespace in and printed text out. The domain logic is mostly separate (example:
`batch_route.route(root, args)` reads six attributes and returns a Response; only `cmd_route` prints).

**Library adapter, as a shim (recommended first)**
- `shop_lib.call("<service>.<operation>", root, **params)`:
  1. Look the operation up in cli.toml's `[operations]` table: its command, and the option or position of each
     parameter.
  2. Build the argv.
  3. Parse it with the program's own parser, so defaults hold.
  4. Run the handler through `respond` in the same process and return the `Response`.
- A route call costs 0.111 s as a subprocess. 0.079 s of that is importing the modules (measured here), so in-process
  saves about 0.1 s a call.
- `redirect_stdout` is global to the process, so in-process calls must run one at a time. Parallel callers need a
  process pool.
- Size: one new module of about 150-250 lines and its tests. No handler changes.

**RPC adapter (MCP over stdio, or HTTP)**
- Each operation in cli.toml (not `[unexposed]`) becomes a tool.
- Its input schema comes from the domain model's parameters (types and object kinds, as `langgraph_target.parameters`
  already reads them).
- The tool calls the library shim and returns `Response.as_dict()`.
- Size: about 200-300 lines with a hand-rolled JSON-RPC server, or fewer with the MCP SDK as a dependency.

**What the adapter contract would need to name**
- Today cli.toml maps operations to commands and options, and `adapter_cli_check` v_a1-v_a4 checks it both ways
  against argparse.
- For the shim, the library and RPC adapters need no table of their own. They derive from cli.toml, plus a
  `[library]`/`[rpc]` exposure list, or reuse `[unexposed]`.
- Analogous checks would be:
  - v_l1: every exposed operation is callable;
  - v_l2: each parameter is spelled;
  - v_r1: each tool's schema matches the model's parameters.
- A true typed core would need a `library.toml` naming `module:function` per operation, with v_a3/v_a4's analogues run
  against the function signature instead of argparse.

**The full refactor (a typed core, each handler `fn(root, **params) -> Response`, printing only in the CLI adapter)**
- It touches about 67 handler files and 86 printing files, several thousand lines.
- That is a multi-batch chore. Do it file by file as work names them, not as one item.

## 4. Recommendation

**Do not keep LangGraph as the runtime.**
- Make the compiled program orchestrator-neutral. It already is data: `langgraph_target.program()` returns `{entry,
  nodes, route, takes}`, and the source embeds it as `PROGRAM`.
- Replace `build`/`router`/the reducers with a stdlib as-completed loop:
  - a queue of requests and a `ThreadPoolExecutor` of node runs;
  - each completed node run routed at once;
  - own-thing requests deduped while pending or running;
  - the exit's Send replaced by "an `ends` sets the outcome";
  - a step limit.
- Keep the route command, `run_script`, `run_agent`, the prompts and every graph-runner line (r18-r23) unchanged.
- Judge it by parity on i1358's seven-path harness (`.shop/scratch/i1358-rerun2-harness/`, scripted agents, cheap), the
  same paths and ends. The time gain shows only with uneven real agents.
- The `--target langgraph` name and its adapter spec (`adapters/langgraph/`) then go:
  - either renamed to a neutral target such as `--target program`, with the LangGraph provider contract retired;
  - or kept as a second emitter only if someone wants LangSmith or Studio. Nothing asks for that today.

**i1265 (the side-by-side with real agents)** should not wait on the swap:
- The routing, the nodes and the prompts are the same in either runtime, so its findings on cost, review and the change
  carry over.
- Its wall time under LangGraph includes the superstep barrier. Record the per-step wait (slowest minus each node) so
  the comparison can be corrected.
- Its dependency on i1408 is met by this record.

**i1271 (migration research)**
- The target is the neutral runtime driven by `work batch route`, not LangGraph.
- That retires batch_next/advance's hand-written stepping and the haiku runner rounds of batch.js.
- It names how a Claude Code session starts the program and reads its result, which today means billing agents through
  `claude -p`.

## Items and decisions the session should write (proposed, not written)

1. **Design-decision (judgement):** "A compiled graph runs on an orchestrator-neutral runtime: the program's data run
   by a loop over its service's route command; an orchestrator library is an adapter of it, never the runtime." Why:
   decision 0193 left LangGraph only wiring, and the shop's files already give it state and resume.
2. **Item:** "The compiled batches.run program runs its node runs as each completes, by a standard-library loop over
   `work batch route`, in place of LangGraph's state graph, ending each of i1358's seven paths as before." Why: it drops
   about 20 dependencies, removes the superstep barrier and makes the `last` reliance explicit.
3. **Item (after 2):** "spec compile's program target is named for the graph runner, not LangGraph; the LangGraph
   provider contract and adapter spec are retired." Why: names follow what runs.
4. **Note on i1386:** a node run's record adds its duration and the line of the routing decision taken, written by the
   runtime into the batch's measurements. Why: telemetry is the runtime's, with no LangSmith needed.
5. **Note on i1265:** record each superstep's wait per node, and state that the runtime swap does not change routing.
6. **Note on i1271:** the migration targets the neutral runtime. LangGraph is not the destination.
7. **Item:** "A library adapter: each exposed operation of cli.toml called in-process by its parameters' names,
   answering the response envelope, checked against the model (v_l1, v_l2)." Why: about 0.1 s saved per call, and the
   base for RPC.
8. **Idea:** "An MCP adapter over the library adapter: a tool per exposed operation, its schema from the domain model."
   Why: quote-259's RPC adapter.
9. **Design-decision (judgement), or a chore rule:** "A handler returns its Response and prints nothing; printing is
   the CLI adapter's." It applies file by file as work touches handlers. Why: it shrinks the shim's reliance on stdout
   capture over time without a big-bang refactor.
