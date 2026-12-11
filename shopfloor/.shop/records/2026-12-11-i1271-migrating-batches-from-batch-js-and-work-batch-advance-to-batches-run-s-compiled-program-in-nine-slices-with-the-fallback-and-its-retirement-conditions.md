---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1271-migrating-batches-from-batch-js-and-work-batch-advance-to-batches-run-s-compiled-program-in-nine-slices-with-the-fallback-and-its-retirement-conditions
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1271: migrating batches from batch.js and work batch advance to batches.run's compiled program, in nine slices, with the fallback and its retirement conditions

i1271's research, written 2026-12-11 after i1265's runs 8, 9 and 10 and the run 10 side-by-side, read-only against
`main` at `a7df78937`. Per quote-236 it says what changes when batches move from the batch workflow
(`plugin/workflows/batch.js`) and `work batch advance` to running batches.run's compiled program, in what order,
and what stays as fallback. It writes no item. Section 5 proposes titles for the session.

Sources read:
- the i1265 run 8, 9 and 10 records and the run 10 side-by-side;
- the design for decision 0193 and the i1408 analysis;
- decisions 0177, 0193 and 0194, and adapter decision 0011;
- i1409 (withdrawn: directive-28 keeps LangGraph), i1386, i1416, i1258, i1360, i1448 and i1451;
- `plugin/workflows/batch.js`, `plugin/skills/building-a-batch/SKILL.md`, `plugin/scripts/langgraph_{source,nodes,prompts,runtime}.py`,
  `batch_cli.py`, `batch_next.py`, `batch_advance.py`, `measure_batch_{read,sessions,startup}.py`,
  `spec/adapters/graph.toml` and `cli.toml`;
- the run 10 harness (`.shop/scratch/i1265-run10-harness/`) and its agent log;
- the run 10 builder's `claude -p` transcript, and the usual batch-357's b277 implementer transcript.

## 0. A finding first: the program's agents run without the repository's CLAUDE.md

The usual b277 implementer and the program's b277 builder did not have the same context.
- **The usual implementer** was a Workflow subagent (`…/subagents/workflows/wf_b877aa71-034/agent-a2ac43e1158520a43.jsonl`).
  `/home/vscode/shopsystem-bdd/CLAUDE.md` was loaded into its context. That file includes the working rule "Requirement
  lines are what the rest of the system stands on: when work touches spec lines or requests, weigh their clarity and
  checkability first". The phrase occurs twice in that transcript.
- **The program's builder** (`claude -p`, session `1439b551-…`, under
  `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor--shop-scratch-i1265-run10-shopfloor/`) never had the rule
  in context: the phrase occurs 0 times. It made no Read of any CLAUDE.md, although its agent definition asks it to
  read one.
- The chore builder and the reviewer of run 10 were the same.
- **The cause:** `langgraph_nodes.run_agent` starts every agent with `--setting-sources ""`, which is how its grants
  are isolated. That isolation also leaves the project's instructions out.

So run 10's judgement difference on b277 has a concrete candidate cause besides chance. The usual implementer parked
r54 as unreachable; the program's builder built it as worded. The usual side had the rule that asks for exactly that
judgement; the program's side did not. Two other differences come from the same isolation:
- the program does not pass the settings' `[agents]` models (i1224) to `claude -p`. `batch_next` gives an `agent
  model` with every step, and batch.js uses it. graph.toml says the model is the agent definition's;
- the program's first prompt carries each directive's whole text, about 2.8 k tokens more than the usual (run 10, Cost).

The record shows this has to be closed before any paired run is read as evidence about judgement.

## 1. What changes, item by item

### 1.1 The live path

| | today (decision 0177) | after the migration |
|---|---|---|
| who starts it | the session that ran `work batch start` calls the Workflow tool with `workflows/batch.js` and `{batch, root, scripts, directives, tag}` (building-a-batch step 2) | the same session runs `shop work batch run <batch>` with the program as its driver, in the background. `work batch run` already exists as batches.run's entry (r325, r326, r354), and today it only runs the first advance |
| from what | batch.js, shipped in the plugin | the program `shop spec compile --target langgraph --operation batches.run` writes. Today it is compiled from this repository's own spec, and its `CONTEXT`, `PROGRAMS` and `PLUGIN` are absolute paths of the compiling checkout (`langgraph_source.source`) |
| where it runs | inside the session's Claude Code process; agents are Workflow subagents | a `python3` process beside the session. Its agents are `claude -p` processes with cwd the context folder, isolated by `--setting-sources ""` |
| how the session waits | the Workflow tool returns at `stop`, with progress shown by phase | Bash `run_in_background` (its exit notice wakes the session). Progress is followed with the Monitor tool on the run's node-run log. A foreground wait is forbidden (building-a-batch) |
| how the PR is relayed | batch.js returns `final`, `report` and `afterMerge` | the program prints its final state (`outcome`, `trace`, `cost`, `runs`), and r354 names the proposed change. The session relays the PR and then, as today, runs `work batch merged` and `measure batch` after the merge |
| GH_TOKEN | each agent prompt says `unset GH_TOKEN` (batch.js `RULES`) | the program's prompts say the same (`langgraph_prompts` line 20). The shop's own push and `gh` calls inherit the program's environment, so the session launches it with GH_TOKEN unset (directive-3; the harness did `os.environ.pop`) |

**What the plugin owns that the harness gave.** The harness is `start.py`, `compile.py`, `run.py`, `gh_stub.py`,
`summarize.py`, `loadlog.py` and `bashcalls.py`.
- **Owned by the plugin:**
  - `run.py`'s wrapper: each shop invocation timed and logged (`cmds.jsonl`), and each `claude -p` result kept
    whole (`agents.jsonl`: cost, usage, turns, `session_id`, `permission_denials`). This becomes the program's own
    node-run log, in the batch's driver folder (`.shop/worktrees/batch-<n>-driver/`, beside the brief, never
    committed). It replaces the default `--run-folder`, which is a temporary directory today.
  - `summarize.py`: becomes measurement (1.4).
  - `bashcalls.py` (denials): becomes the log's `permission_denials`.
  - `compile.py`: becomes a step of `work batch run`. Either it compiles, or, for plugin users, it reads a shipped
    program (1.5).
- **Not owned:**
  - the clone and bare remote, and `gh_stub.py`: they exist only because an experiment must not push or open a real
    PR. A future experiment's dry run is i1360's (skills to run a spike or an experiment);
  - `start.py`: it is `work batch start`, unchanged;
  - `loadlog.py`: an analysis aid.

### 1.2 The skills and agents that drive a batch

- **`plugin/skills/building-a-batch/SKILL.md`**
  - Step 2 changes: start the program and wait on it. When the run ends refused or broken, carry the batch on with
    batch.js. Because the batch's state is the shop's, batch.js re-enters it through `work batch run` (r325, r326).
  - The paragraph on the advance loop (step 2's third paragraph) and the driver agent's Monitor rules stay only while
    batch.js stays.
  - Steps 3-7 stay. They are the shop's operations that the graph's service nodes call.
- **`plugin/workflows/batch.js`**: kept as the fallback, then retired (section 2). Its registered workflow is the
  `shopfloor:shopfloor-batch` skill; it goes with it.
- **The agents** (`plugin/agents/batch-implementer.md`, `pr-reviewer.md`) stay. The program already runs them with
  `--agent`.
  - Their text assumes a Workflow dispatch ("A batch's driver dispatched you").
  - The project instructions must reach them under `claude -p` (section 0).
  - batch.js's judging agent (`judge`: a stronger model for `park item`, `abandon batch` refused, a refused
    `prepare task` or `submit batch`, `look at failure`) has no program counterpart. `implementers.look at` covers
    `look at failure`. Every other judgement step either has a routing decision (park, abandon) or ends the run
    refused when no line takes it. **Under the program, a step batch.js judges ends the run and goes to the fallback.**
- **`plugin/scripts/batch_driver.py`** (the batch brief): it tells the driver its loop on `work batch advance`
  (b1004). It is reworded when advance goes.
- **Docs**: `plugin/docs/recipes.md`, `upgrading.md` and `reference/commands.md`, where `spec compile --target
  langgraph` calls itself "an experiment beside the batch workflow". The repository's CLAUDE.md line "A batch
  likewise: … dispatches one fresh agent" is already stale against 0177. It is edited between batches.
- **A design-decision** supersedes 0177 when the program becomes the default. It says the program runs a batch, and
  the workflow is the fallback until it is retired.

### 1.3 The advance step list and `work batch route`

`work batch route` (`batch_route.py`, `batch_route_build.py`, `batch_route_review.py`, `batch_route_conclude.py`)
**stays**. It is the graph's transition function, per decision 0193. Each step of advance maps to the program:

| advance / next step | taken today by | under the program |
|---|---|---|
| `prepare task` | advance: `work batch resume` | `batches.resume` node, routed |
| `build task` | batch.js: one implementer each | `implementers.build` Send per task |
| `finish task` | advance: `work batch done` | `batches.finish` node |
| `finish task` refused | batch.js: `repair` | `implementers.repair` (r289); the third refusal parks (r290) |
| `submit batch` | advance: `work batch review` | `batches.submit` |
| `review change` | advance: `brief`; batch.js: reviewer plus conclude runner | `batches.brief`, `reviews.review`, `reviews.conclude` (the reply kept at the findings file, `langgraph_nodes.kept`) |
| `fix finding` | batch.js: `fix` | `implementers.correct` |
| `fix task` (merge branch, kept change, failed tests) | batch.js: `settle` | `implementers.repair` with the refused submit's repairs (r341-r344, r359) |
| `look at failure` | batch.js: judge | `implementers.look at` (i1417) |
| `park item` | batch.js: judge, or `--question` | `batches.park` routed from an open question (r259, r262, r270) |
| `abandon batch` | advance | `batches.abandon` (r271) |
| `stop` | advance | an exit, ending `{outcome: done}` (r287) |

**What goes, at the end:**
- `work batch advance` (`batch_advance.py`) and `work batch next` (`batch_next.py`'s `pick`), with their lines. Those
  are the 18 lines of batches.md whose trigger is "the driver advances the batch" (r211-r222 among them) and the 15
  poll lines ("asks the driver to …", g141-g165). They are retired, never edited, and the routing decisions already
  hold their logic.
- advance's `--question` passing.
- the `steps taken` and `agent models` fields. The role-to-model map (`agent_models.ROLE_OF`, keyed by instruction)
  moves to the operations.
- the tests that run advance: 14 test files name it, including `tests/scripts/test_batch_workflow.py`,
  `test_batch_advance_question.py` and `tests/scenarios/batches_handlers_driven*.py`.

**What stays:**
- every shop operation the nodes call (resume, done, review, brief, reviewed, park, abandon);
- `batch_queries.py`, shared since decision 0193.

**One gap to note while both drivers live:** design 0193 §4 asked for a parity test that finds route's requests equal
to `work batch next`'s step over fixture states. Only `tests/scripts/test_batch_route_review.py` compares the two,
and only for a refused submit's repairs. Until advance goes, a change to one router can drift from the other unseen.

### 1.4 The measurements

`shop measure batch` reads Claude Code's store under the root's project directory (`measure_batch_read.project_dir`).
It assigns roles by each subagent's meta description: `t<k>` implementing, `fix` fixing, `review` review, and the
`<batch> driver` dispatch for planning (`measure_batch_sessions.WORDS`, `measure_batch_startup`). Under the program:
- **The program's agents are main sessions.**
  - `claude -p` keeps its transcript at `~/.claude/projects/<the context folder, encoded>/<session_id>.jsonl`. This was
    verified on run 10's builder.
  - So in the live repository they land in the same project directory as the session's own transcripts. They have
    no meta file and no description, so `measure_batch_startup` counts them as **digressions, in no role**.
  - The starting session never dispatches `<batch> driver`, so its whole window up to the end is counted as start-up.
- **The review wait has no reviewer.** It runs from the reviewer subagent described `<batch> review <k>`, and no
  such subagent exists.
- **What has to change:**
  - The program's node-run log names each agent's `session_id` with its operation and task.
  - `measure batch` reads roles from that log: build, repair and look at are implementing; correct is fixing; review
    is review. Shop invocation time and the program's own time become the rest.
  - It takes each agent's tokens either from its transcript or from the `usage` that `claude -p` returns. The two
    agree to the cent (run 10, Cost).
- **The record names its driver**, so `measure review batches` (reviewing-operations) and `measure compare` do not
  mix trends across the switch.
- i1386 (telemetry of a graph's run) is the core-line half of this. The person held it until after epic-2.

### 1.5 LangGraph where the plugin runs

- **How much LangGraph is used.** The program imports `langgraph` lazily, inside `build` and the router. Here it is
  1.3.0 in the system interpreter, and the adapter's provider contract pins 1.3.0
  (`adapters/langgraph/provider/…/langgraph/1.3.0/contract.toml`). Since adapter decision 0011, LangGraph runs a
  thread pool per task chain inside one node run and joins at submit. Its own share of the run is small (i1408).
- **The dependency.** It is real: about 20 packages (langchain-core, langgraph-checkpoint, pydantic and others). The
  plugin installs nothing for it today. The closest precedent is `tools_deb.py`, which installs a pinned `zstandard`
  wheel into the interpreter when needed.
- **Three choices**, and the last is the person's (directive-28 keeps LangGraph):
  - (a) `work batch run` refuses at the start, naming the package and its pinned version, and the skill falls back
    to batch.js;
  - (b) the plugin installs LangGraph at its pinned version into a virtual environment of its own on first use;
  - (c) the stdlib runner of i1409, withdrawn by the person's choice.
- (a) is the slice. (b) comes only when plugin users get the program (slice 7).
- **The program is bound to this repository as compiled.**
  - batches.run is declared only in shopfloor's own spec, so a user's context has no batches service to compile from.
  - `PROGRAMS` is read from the context's `cli.toml` `[programs]`.
  - `CONTEXT` and `PLUGIN` are absolute paths of the compiling checkout.
  - Plugin users therefore need the program shipped: written at release from this context's spec, and taking the
    context folder and the shop's location at run time.

## 2. In what order, as slices each shippable alone

Every slice keeps batch.js and `work batch advance` working. The fallback ladder until slice 8 is:
1. the program;
2. if the program refuses or breaks, batch.js re-entering the same batch;
3. if the Workflow tool is missing, the driver agent;
4. the steps by hand.

| # | slice | ships | depends on | condition to go on |
|---|---|---|---|---|
| 1 | **Agent context at parity.** The program's agents get the project instructions and the role's model from the settings; E1 | the program's agents only; nothing live changes | none | a check that a program agent's first request holds CLAUDE.md's working rules |
| 2 | **Evidence** (research): i1451's paired runs on items both sides build, after slice 1, decomposed per request, with judgement noted per item | records only | 1 | at least three paired runs where no item is judged differently without a cause found; cost per item within the usual band, or the gap explained and shaped |
| 3 | **The run owned by the plugin, opt-in.** `work batch run` runs the program (compiled in the run), with a node-run log in the driver folder, a refusal where LangGraph is missing, one run per batch at a time, and a parity test of route against next | a way to run a batch by the program in this repository, used by hand | 1 | i1358's seven paths pass through it in the scripted test (i1385's harness) |
| 4 | **Measurement of a program-run batch.** `measure batch` reads the node-run log; the record names its driver | figures for program-run batches; nothing else changes | 3 | `measure batch` on a program-run batch gives roles, cost and the review wait as for a workflow batch |
| 5 | **Live, opt-in by setting.** building-a-batch step 2 runs the program when the settings name it; it waits on the exit notice, relays the PR, and hands a refused or broken run to batch.js | this repository runs batches by the program when the setting is on | 3, 4 | a handover test: batch.js carries on a batch the program stopped at each node it can stop at |
| 6 | **Default in this repository.** The setting is on for shopfloor; a design-decision supersedes 0177 | the program is this repository's driver; batch.js is the automatic fallback | 2, 5 | see the retirement conditions below |
| 7 | **Plugin users.** The plugin ships the compiled program with run-time context and paths; LangGraph is installed pinned or the run falls back; docs updated | users may run batches by the program; workflow stays their default until it holds | 6, and i1448's brainstorm settled (section 3.4) | one release with users on it and no fallback reported through reviewing-reports |
| 8 | **Retire batch.js.** The workflow and the shopfloor-batch workflow go; building-a-batch's fallback is re-running `work batch run` (re-entry), then the driver agent, then the steps by hand | one driver | the conditions below | |
| 9 | **Retire `work batch advance` and `work batch next`.** Their lines are retired, their tests go, and the brief and driver-agent fallback are reworded to the steps without advance | one router | 8 | |

**When to retire each piece:**
- **batch.js**, at slice 8, once all of these hold:
  - (i) ten consecutive batches in this repository run by the program with no handover to batch.js, or each handover
    with its cause delivered as an item;
  - (ii) `measure review batches` over those batches shows cost per item and wall time in the workflow's band;
  - (iii) one published release with the program as users' default, and no report of a fallback.
- **`work batch advance` and `work batch next`**, at slice 9:
  - only after batch.js is gone, since advance's only callers are batch.js and the driver-agent text of
    building-a-batch;
  - once the driver-agent fallback is written without advance.
- **The driver agent and the steps by hand** stay. They are the last resort where neither the program nor Claude
  Code's Workflow tool runs.

## 3. Open risks

1. **Judgement differences.**
   - Run 10's b277 is one sample. Section 0 gives it a likely cause, the missing CLAUDE.md. Slice 1 removes that cause
     and slice 2 re-measures.
   - Beyond it, the program has no judging agent. Each step batch.js hands to a stronger model ends the run, and the
     fallback's rate decides slice 6.
   - The usual implementer's question was sound and the item was badly shaped. The program's reviewer saw the same
     flaw (f1) and graded it a minor observation. That is reviewer calibration, which applies to both drivers.
   - Worth one line in slice 2's runs: does the reviewer under `claude -p` read the same rules?
2. **Cost (i1451).**
   - Per request it is at parity after 0.73.0.
   - Per item it is open: 81 requests on b277 against 37-49 usual.
   - Still on the program's side: a first prompt 2.8 k tokens larger (the directives' whole text and the tool
     rules), and a cold start where each agent writes about 13 k tokens and reads none (E2, about $0.035 an agent).
   - On the usual side: the haiku runner rounds of batch.js ($0.09 a batch in batch-357), plus each round's latency.
     The program's route takes 0.1 s.
3. **Superstep and runtime choice.**
   - Adapter decision 0011 fixed the barrier (T1 held in runs 4-10). What LangGraph still does is join the task chains
     at submit and dedup the run's own requests.
   - The person kept LangGraph (directive-28; i1409 withdrawn). The cost of that choice falls at slice 7, a 20-package
     install on every user's machine against the pinned contract.
   - If that install proves a burden, the person can reopen the runtime choice. The routing, nodes and prompts carry
     over unchanged (i1408 §4).
4. **How i1448 would reshape it.**
   - If the core moves behind ports, the program's `run_script` (a subprocess per shop invocation, about 0.08 s of
     import each) becomes an in-process library call.
   - `work batch route` becomes a core function the program calls, and the program becomes one driving adapter of
     batches.run beside the CLI and MCP.
   - Slices 1-6 do not wait on it. Their surfaces are operations and data (the run's reply, the node-run log), which
     i1448 keeps.
   - They should not add new parsing of printed text.
   - Slice 7 should wait for i1448's brainstorm. Shipping a program to users that embeds the subprocess plumbing and
     the compiling checkout's paths, then reworking it, costs users a migration.
5. **The session's lifetime and visibility.**
   - A background run dies with the session that started it. The program's agents are separate `claude -p`
     processes; a killed parent may orphan them (i1259 found SIGKILL orphans tool processes).
   - Re-entry through `work batch run` resumes from the shop's state (run 3b showed this for the program). A test
     that batch.js re-enters any stopped program state is slice 5's condition.
   - The person loses the Workflow tool's live phase display. The node-run log, followed by Monitor, replaces it.
6. **Two routers until slice 9.** The 0193 parity test is not built (1.3). A fix to one router that misses the other
   is the main correctness risk while both drivers live.
7. **Two drivers on one batch.** `batch_git` locks each shop invocation (`shop-batch.lock`), but nothing stops a
   program run and a batch.js run from driving one batch at once. A handover that starts too early would do that.
8. **Billing and isolation of `claude -p`.**
   - Headless agents bill as their own sessions. Whether they draw on the same plan as the session's subagents is the
     person's matter to confirm before slice 6.
   - The `--setting-sources ""` isolation is also why hooks and project settings do not reach them. That is wanted
     for grants, unwanted for instructions (section 0).

## 4. What stays as fallback, in one place

- **batch.js** stays until slice 8's conditions: ten clean program batches, cost in band, and one user release with
  no fallback.
- **`work batch advance` and `work batch next`** stay until slice 9, which comes after batch.js goes.
- **`work batch route`, every shop operation the nodes call, `batch_queries.py`, the agents and the driver-agent and
  steps-by-hand fallbacks of building-a-batch** stay.
- **The compile target** stays named `langgraph` (directive-28).

## 5. Items each slice would be (titles in requirement terms; none written)

Existing items that cover part of a slice are marked **[covers]**. Items that become moot at a slice are marked
**[moot at]**.

**Slice 1: agent context at parity**
- A program's agent node runs with the context's project instructions (its CLAUDE.md) in its context, as a
  batch-implementer the batch workflow dispatches does, its grants still isolated.
- A program's agent node runs on the model the settings' `[agents]` give its role, as the batch workflow's agents do
  (i1224).
- **[covers]** i1450: shop reads `--root` before the tool word as it does after it (run 10 E1).
- Optional: a node that starts two agents at once starts the second after the first has written the shared prompt's
  cache (run 10 E2).

**Slice 2: evidence**
- **[covers]** i1451: research on why a program-run batch costs more than the usual on the same items. Its method
  gains one step: run after slice 1, and note per item whether each side asked a question.
- **[covers]** i1360 for the experiment skill, if the session wants the paired runs repeatable without a hand-made
  harness.

**Slice 3: the run owned by the plugin, opt-in**
- Running a batch with the program as its driver compiles batches.run's program for the batch's base, runs it with
  its run folder in the batch's driver folder, and replies with the run's outcome and the batch's proposed change.
- A program run keeps a log of each node run in the batch's driver folder: its operation, task, start, duration,
  outcome, reason, cost, tokens, permission denials and its agent's session.
- Running a batch with the program is refused where LangGraph is not installed, naming the package and its pinned
  version.
- A batch is driven by one run at a time: a second run of the batch, by the program or by the batch workflow, is
  refused while another holds it, naming the holder.
- The routing of batches.run returns, over fixture batch states, the request that the poll of the batch returns for
  the same state, but for the differences its lines make on purpose (design 0193 §4).
- **[covers]** in part: i1386, for what a node run's record holds in core lines. The person held it until after
  epic-2, so this slice's log can be the adapter's until then.

**Slice 4: measurement**
- The measurement of a batch run by the program counts each agent by the operation of its node run in the run's log
  (build, repair and look at implementing; correct fixing; review review), never as a digression, and its review
  wait from the reviewer's last request.
- A batch's measurement names the driver that ran it, and the operational review compares batches of one driver.
- **[covers]** i1386 (core lines); b19, tuning telemetry on real batches, loosely.

**Slice 5: live, opt-in**
- The batches setting names the batch's driver, the program or the workflow, with the workflow as default.
- building-a-batch runs a batch by the program when the setting names it. It waits on the run's end without a
  foreground wait, relays the pull request, and carries a refused or broken run on with the batch workflow from where
  the run stopped.
- The batch workflow carries on a batch a program run left at any node it can stop at (refused, broken, killed
  mid-build), shown by a test over a fixture batch for each such node.

**Slice 6: default in this repository**
- Design-decision (judgement), superseding 0177: a batch is run by batches.run's compiled program, and the batch
  workflow is its fallback until retired.
- shopfloor's settings name the program as the batch's driver. The repository's CLAUDE.md batch line is reworded
  between batches.

**Slice 7: plugin users**
- The published plugin holds batches.run's compiled program, written at release from this context's spec and kept
  equal to a fresh compile by a test. It takes the context folder and the shop's own location at run time.
- The plugin installs LangGraph at its pinned version into a virtual environment of its own when a batch first runs
  by the program, or the run falls back to the batch workflow where it cannot.
- **[covers]** in its shape: i1448 (brainstorm first). i1410 and i1411 (library and MCP adapters) bear on it if
  i1448 decides the program calls the core in-process.

**Slice 8: retire batch.js**
- The batch workflow and its registered workflow go. building-a-batch runs every batch by the program and carries a
  refused run on by running the batch again, then by the driver agent.
- **[moot at]** i1253, i1345, i1445 (batch.js-only fixes). Withdraw them here, or leave them unbuilt from slice 6.

**Slice 9: retire advance and next**
- The batches service's advance and poll go:
  - the lines whose trigger is the driver advancing or polling the batch are retired;
  - the decisions they held are kept by batches.run's routing decisions;
  - the collection queries stay shared.
- The batch brief and building-a-batch's driver-agent fallback name the batch's own steps (resume, done, review,
  brief, reviewed, park, abandon) with no advance.
- **[moot at]** b1006, b1033, b1050 and i1249 (advance's own defects).
- **[covers]** i1447, for the wording of the retired lines' replacements (no "command" for a CLI invocation).

**Not a slice of its own:** i1258 and i1259 (agent orchestration service, MCP work port). The person deferred them
until an adapter needs a pool or out-of-band health. Slice 5's lifetime risk (3.5) is the first place such a need
could show.
