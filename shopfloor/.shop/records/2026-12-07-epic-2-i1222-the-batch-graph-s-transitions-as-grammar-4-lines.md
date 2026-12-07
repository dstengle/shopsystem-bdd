---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-07-epic-2-i1222-the-batch-graph-s-transitions-as-grammar-4-lines
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-07
---

# epic-2, i1222: the batch graph's transitions as grammar 4 lines

# epic-2, i1222: the batch graph's transitions as grammar 4 lines

Research for i1222 (epic-2), 2026-12-07, run as a workflow of four agents: an inventory of the batch graph as it runs, a survey of grammar 4's constructs, a drafter who wrote every transition as lines in a scratch worktree with the model lines and entries they needed, and a verifier who tried to make each refusal parse with words alone and read each parsing line's meaning. The worktree is removed; nothing of it is on main.

## Summary

- Most of what looked like missing constructs is missing words: a state relation `<K> answers <request>`, used in a response, ties a reply's output to the next request's input.
- Four constructs are missing: (1) a guard that reads the replied request (a While or a relative clause in the trigger binds the indexical \"the request the trigger makes\", not the replied request), blocking routing by verdict, by a step's instruction and by re-review triage; (2) a refusal's reason in a reply trigger (about 8 transitions); (3) a response naming an operation with no parameter is an event atom, not a request (about 15 transitions; the checks v_m7 and v_pb1 do not count it); (4) a fan-out of requests that carry parameters (\"every K\"), 2 central transitions.
- Joins parse today only as state guards, not as \"every reply of this fan-out has come back\"; the priority order of `pick` has no counterpart in the lines; round caps and identical-step stops are the execution context's, not business lines.
- The batch machinery itself has edges only in prose, and one dead edge: a task's `failed` status is never set, so r143 and park item from a failed task never fire; an implementer's question is discarded and the build re-dispatched; the third-review park is not enforced.

## 1. The batch graph as it runs

**Batch graph as it runs today (read-only inventory, epic-2 / i1222)**

Sources (all under /home/vscode/shopsystem-bdd/shopfloor): `plugin/workflows/batch.js` (the loop), `plugin/scripts/batch_advance.py` (the advance), `plugin/scripts/batch_next.py` (poll and `pick`), `batch_reviewed.py`, `batch_review.py`, `batch_tasks.py`, the `building-a-batch` skill, the two agent definitions, `spec/modules/execution.md` and `spec/capabilities/batches.md`.

The batch runs as a hub and spokes. Every agent node goes back to one router, `advance`, and `advance` picks the next node from on-disk state through `pick` (`batch_next.py:98-133`). It checks in this fixed order: stop, review change, abandon, fix finding, park, finish, build, prepare, fix task, look at failure, submit. No agent node names its successor.

### (1) Nodes

| Node | Port | Inputs | Outcomes and what each returns | Where |
|---|---|---|---|---|
| advance(batch) | batches service (run by a haiku runner agent) | batch | `returned` → a batch step: instruction, tasks, brief, review folder, finding, `steps taken`, `refused`, `failed tests` | execution.md:83; batch_advance.py:100-119; batch.js:38-46 |
| poll(batch) | batches | batch | `returned` → the batch step | execution.md:82; batch_next.py:167 |
| resume(batch) ("prepare task") | batches | batch | done (pending→running, worktrees made); refused | execution.md:71; batch_advance.py:60; batch_tasks.py:146 |
| finish(task) ("finish task", `done`) | batches | task | done (task→done); refused: chore breaking, file outside the chore, change touching a feature, layout path, plus failing tests | execution.md:72; batch_tasks.py:238 |
| submit(batch) ("submit batch", `review`) | batches | batch | done → the proposed change, batch building→in-review (batch_review.py:179); refused: task not done, change citing no item, no base merge; also a conflict or failing tests in the code | execution.md:74; batch_advance.py:73 |
| brief | batches (`work batch brief`) | batch | done → review folder holding a brief for the head | batch_advance.py:85, 93-95 |
| conclude(review) (`reviewed`) | reviews service | batch, reply transcript | done → batch in-review→building (a fix-now finding is open) or →awaiting-merge; refused (findings unreadable) | execution.md:87; batch_reviewed.py:104 |
| park(item) | batches | item, question | done (item→needs-input, task→pending) | execution.md:73; batch_tasks.py:262-277 |
| abandon(batch) | batches | batch | done (→abandoned) | execution.md:76; batch_close.py:128 |
| build task | batch-implementer agent (opus) | task, item, branch, path of the batch brief, directives | a reply: commits citing `Item:`, or one question | batch.js:48-55; batch-implementer.md:49-51 |
| fix refused finish | batch-implementer | task, refusal text, failed tests | reply: commits | batch.js:57-61 |
| review change | pr-reviewer agent (opus) | path of brief.md | reply = findings-file text: verdict, findings, each with a grade and a triage | batch.js:63-66; pr-reviewer.md:72-99; execution.md:86 (`reviews.review`) |
| conclude runner | haiku agent | reviewer's meta description | `saved` true/false plus a note | batch.js:71-76 |
| fix finding | batch-implementer | finding, item, branch | reply: commits with `Item:` and `Finding:` | batch.js:79-83 |
| judge | general agent (no agentType) | the whole step JSON | free text; may run park, abandon or a merge | batch.js:85-88 |

The model declares no port for build, fix or judge. `execution.md` has `pr-reviewer kind of dispatch` (:65) and `actor the driver` (:127), and no implementer or judge operation.

### (2) Transitions

`advance` consumes the deterministic nodes internally: `action` (`batch_advance.py:90-97`) loops resume, done, review, brief and reviewed until it reaches a step that needs an agent. A refusal stops that loop (:106, :111) and is returned as `refused`.

| From → outcome | Next node(s), inputs | Guard (business state) | Decided at |
|---|---|---|---|
| poll → prepare task | resume (inside advance) | building; pending tasks; none running or failed | r153; r211; batch_advance.py:97 |
| resume done | poll → build task | running tasks with no commit citing their item | r159, r211; batch_next.py:122 |
| advance → build task | N × build task (parallel) | — | batch.js:100, 53 |
| build task → reply (commits) | advance → finish (inside) | a running task's branch has a commit citing its item | r144/r244; batch_next.py:119 |
| build task → question | **none**: the reply is discarded; advance returns build task again; after 3 identical steps batch.js stops | — | batch.js:53, 94-97; the park is prose only (SKILL.md:29) |
| finish done (last task) | submit (inside), then brief, then return review change | all tasks done, suite green | r212, r214, r141 |
| finish refused | fix refused finish, given the refusal and failed tests | — | r213; batch.js:101; batch_advance.py:117 |
| submit refused (conflict) | fix task → judge | all done, branches clash | r158; batch.js:104 |
| submit refused (item scenario breaks) | fix task → judge | no fix since the refused run | r161, r215; batch_next.py:129 |
| submit refused (no item's scenario) | look at failure → judge | — | r162 |
| fix committed after a refused submit | submit batch again | a fix exists | r163; batch_next.py:18 |
| submit done | brief (inside) → review change | in-review; no brief for the head | r218, r221 |
| advance → review change (brief written, no reply) | review change, given the brief path | in-review | r222; batch.js:102 |
| review change → reply | conclude runner → `reviewed` | runs outside advance | batch.js:72-75 (advance can do this itself, batch_advance.py:96) |
| conclude → building with fix now | fix finding, one finding | building; unfixed findings | r219, r148; batch_next.py:113 |
| fix finding → commits | submit again, brief again, review change (re-review) | the finding is cited by a commit | batch_next.py:50-53, 133 |
| conclude → awaiting-merge | stop | — | r220, r135 |
| poll → park item | judge → park | a task is `failed` | r143 |
| poll → abandon batch | judge → abandon | every item needs-input | r165 |
| finish, prepare or submit step not covered above | judge | — | batch.js:104 |

### (3) Edges that are only in prose or code, with no requirement line

- **Agent replies are not outcomes.** The reply of build, fix and judge is never read (batch.js:53, 81, 86). Only on-disk state routes, so implementer outcomes like "built" or "question" do not exist as declared outcomes.
- **Question → park.** This edge is only in SKILL.md:29 and batch-implementer.md:51. batch.js re-dispatches the build instead, then gives up.
- **Refused finish → implementer.** The guard is batch.js:101, and it uses a new agent, not "the same subagent" (SKILL.md:29). r213 names the step but no refusal.
- **Every judgement step → a generic judge.** The judge picks its own action from SKILL.md steps 5-7 (batch.js:85-87). No line says park, abandon or merge.
- **The conclude path.** Finding the reviewer's transcript by its meta description and running `reviewed` is batch.js-only (:71-75). r219 and r220 put conclude inside advance.
- **Third review → park the items with open findings.** Prose only (SKILL.md:45); neither `pick` nor batch.js enforces it.
- **Re-review ending the loop.** On a re-review, a new finding is fix-now only if the fix's own change is wrong. This lives in the reviewer's prompt (pr-reviewer.md:70).
- **Driver stop guards.** Three identical steps with nothing taken, or 40 rounds, stop the run (batch.js:95-97, 106). No line has them.
- **After awaiting-merge.** merged, measure and the epic reread are a string handed back to the session (batch.js:111; SKILL.md:40).
- **Dead edge.** The task status `failed` is never set by any code (only `batch_plan.py:18` lists it), so r143 and park item from a failed task can never fire.
- **Batch status changes outside advance.** `reopen` (awaiting-merge→building, batch_reopen.py:72) and the base merge (awaiting-merge→in-review, batch_base_merge.py:66) have no advance line.

### (4) Fan-out, join and loops

- **Fan-out and join.** `build task` carries every running task, and batch.js:53 dispatches them with `parallel`. The join is the `await` followed by the next advance; it is implicit, with no line for "all built".
- **Finish is serial.** `finish task` takes one task per step (`finished[:1]`, batch_next.py:121); advance's inner loop finishes each in turn, up to 100 steps (LIMIT, batch_advance.py:27).
- **Fixes are serial too.** `fix finding` returns `unfixed[0]` (batch_next.py:114), one implementer per round, although SKILL.md:42 says to dispatch them all at once.
- **Loops:**
  - build → finish refused → fix → finish (no bound except the identical-step guard);
  - submit refused → fix task or look at failure → submit;
  - review → conclude to building → fix finding (one per round) → submit → brief → review. The bound is in prose only (third review, re-review triage) plus batch.js's 40-round cap;
  - awaiting-merge → in-review or building, through a base merge or a reopen, outside the workflow.

Most of the routing lives in the order of `pick` (batch_next.py:107-133), not in its guards. r211-r222 cover only part of that order: r141-r165 (poll) cover the rest, and the order itself has no line.
## 2. Grammar 4 constructs

I surveyed grammar 4 read-only and parsed every candidate line in `/home/vscode/shopsystem-bdd/shopfloor` with `python3 plugin/scripts/shop spec parse --form "<line>"`. Grammar 4 can already write a transition whose trigger is another port's reply and whose response requests another operation. It cannot yet say what the reply returned, a refusal's reason, or a fan-out of requests that carry parameters.

**(a) A trigger can be another operation's reply.** Construct `reply-trigger` (plugin/grammar/constructs.md:1136; language.md:1845-1895) has the form "<service> completes|returns|refuses the request to <operation verb> <np>". Construct `reply-failure` (constructs.md:1158) adds "fails". The logical form is a referent `r` with `request(r, O, object: x)` and the reply's act on `r`. The trigger does not state the request's parameters.
- Live: batches.md:188 r195 "When the specification service completes the request to apply an item to a specification, the batches service shall validate the specification with the item."
- Also live: checking.md:356 r129 (returns), :359 r130 (refuses), batches.md:191 r196 (fails).
- This parses: "When the reviews service completes the request to review a proposed change, the batches service shall conclude the review." Note "a change" does not parse: the noun is "proposed change".

**(b) A response can request another service's operation with parameters.** Construct `response-request` (constructs.md:1114; language.md:1824) has the form "<doer> shall <operation verb> <np> with the <parameter> <value>".
- r195 parses to `request(e2, specification.check, subject: batches service, object: x4)` plus `param(e2, item, x3)`.
- This parses to `request(e2, batches.amend, ...)` plus `param(e2, review finding, x3)`: "While the triage of a review finding on a proposed change is `fix now`, when the reviews service completes the request to review the proposed change, the batches service shall amend an item with the review finding."
- Two limits:
  - Said with no "with" parameter, the act stays a plain event atom (language.md:1830), e.g. `conclude(e2, ...)`, not `request(e2, reviews.conclude, ...)`. A bare "shall conclude the review" is therefore not counted as a request.
  - "What the request then sets off in the service's own lines is not followed yet" (language.md:1832).

**(c) Outcomes are fixed kinds, and a line branches on the reply verb.**
- The request pack's `outcome` (packs/request.md:20) has the values `done`, `returned`, `refused`, `passed`, `failed`.
- Operations declare them in the model, e.g. modules/execution.md:70-86: `operation submit(batch) outcomes: done → the proposed change | refused: task not done, ...` and `operation advance(batch) outcomes: returned → the batch step`.
- The verb picks the outcome: complete means `done` or `returned`, return `returned`, refuse `refused`, fail `failed`. `spec logic` reads the trigger as `trig(R, reply(K), req(O,()), D, X)` (language.md:1888). Lines on different outcome kinds are therefore different triggers, and two lines on one reply are checked for a clash (L1).
- Gaps:
  - No custom outcome names (approved / changes requested). These would have to be an attribute of the returned thing.
  - A refusal's reason cannot be said in a trigger. "...refuses the request to submit a batch with the reason `task not done`" is refused at "with". Reasons count only through v_m4 (rules.md:1719) and v_pb2 (rules.md:1866). v_pb2 requires every outcome of a port operation to be handled by a core line or excluded by a port line, which already works as a completeness check for a graph.
  - What the reply returned cannot be bound. "While the instruction of a batch step is `review change`, when the batches service returns the request to advance a batch, the driver shall conclude a review of the batch." parses, but the batch step `x1` is free and not tied to the reply. language.md:2233 (gap #11) says a line cannot be conditioned on what an act gives. Routing on the returned content (a verdict, a step) is the main missing construct.

**(d) Fan-out and join.**
- Fan-out by "every" in a response (R6, language.md:309; constructs.md:609): "When the driver advances a batch, the batches service shall finish every task of the batch whose status is `running`." parses to `every [x4: task] ... scope finish(...)`, as an event atom only.
- With parameters it is refused: "...shall amend every item in the batch with the review finding." gives "refused: a request acts on one thing: "every item in the batch" is a plural object of amend" (b420, language.md:1897). A fan-out of requests is a missing construct.
- Join is a state condition. batches.md:245 r214 has "While a batch is `building` and every task of the batch is `done` ..."; r211 has "no task of the batch is `running`", plus count/one/two. There is no "when the last of these replies arrives": a join must be a While over state together with a reply trigger.

**(e) L3 and L1** (plugin/grammar/check.lp:572; plugin/docs/how-it-works.md:166-176; plugin/scripts/spec_solve.py:11).
- L3, an error, is `bad_set`: a line sets an attribute from a pre-value with no `lifecycle` transition to the new value. The lifecycle is declared in the model, e.g. execution.md:33-36 `lifecycle status: building → in-review; ...`. A set with no known pre-value fails when no transition enters the value. L4 (a value no path reaches) is a warning.
- L1, an error: two lines that fire on one trigger in one consistent pre-state and demand opposite things. Two lines on one trigger with compatible responses both fire, which is no finding. Disjoint While states (as in r211-r222) route without a clash. L2 is duplicates, L7 is a "shall not" against a "may".

**(f) Other relevant constructs.**
- **Events:** a trigger is an agent's act (constructs.md:262, `event`). "notify" means "service notifies agent of thing" (request.md:24).
- **Time** (packs/time.md): moment, duration, clock, "clock reaches moment". There is no bound on how long an act takes, and no "eventually" (language.md:2240, 2264; deferred to b127).
- **Where** (constructs.md:110): a standing configuration condition, separate from the transient While.
- **Driver:** the driver is an actor (modules/execution.md:127 `actor the driver kind of agent`; vocabulary/execution.md:72). It can be a line's subject and its doer: "When the batches service returns the request to advance a batch, the driver shall review the proposed change of the batch." parses, but `review(e2, ...)` is an event atom and names no operation.
- **Ports:** a port is a module with `kind: port` (modules/registry.md:3). An operation there can say `compensated by deregister`.

**Checking lines and adding words**
- Check a line: `python3 plugin/scripts/shop spec parse "<line>"`, run in `shopfloor/`. Add `--form` for the logical form, `--item b<n>` to read it with an item's pending terms and model lines, or `--json`. A refusal prints the token where it failed and the words that may follow.
- Where words come from:
  - Model lines (service/operation/outcomes, object/attributes/lifecycle, actor) live in `spec/modules/<module>.md` in a ```` ```model ```` block.
  - Words live in `spec/vocabulary/<module>.md` as a bullet. Examples:
    - verb: `- **conclude** (verb, action) → operation reviews.conclude. Forms: concludes, concluded. Frame: <actor> concludes <review>.` (vocabulary/execution.md:41)
    - noun: `- **batch step** (noun) → object batch step. <gloss>` (:75)
    - actor: `- **the driver** (proper noun) → actor the driver. <gloss>` (:72)
    - attribute: `- **instruction** (attribute) → attribute batch step.instruction. ...` (:76)
    - value: `(noun) → value batch step.instruction <v>` (:87)
- Neither file is written by hand (`spec forms`). An item states them with `shop work line <item> --model "<model line>" --module <module>` (`--port` for a port) and `shop work line <item> --term "<entry>"`. `work batch start` lays them into those files.

**What a transition line needs beyond today's grammar**
1. A way to refer to and condition on what a reply returned (bind "the review" or "the batch step" to the reply's `→` object), or named outcome values.
2. A refusal reason in a reply trigger.
3. A fan-out request with parameters over "every K".
4. Response requests counted as requests even with no parameters.
## 3. The transitions drafted as lines

## The batch graph's transitions as grammar 4 lines: what parses, what is refused, and why

**Headline.** Every transition in the inventory can be written as a grammar 4 line that parses today, except for two things. The first is an edge whose meaning depends on what a reply returned or why it was refused. The second is a fan-out of requests that carry parameters. For both, a fallback parses: state the cause as a While over kept state. That costs the compiler the tie between a line and the reply that set it off.

### Setup and scope

- **Worktree.** `/tmp/claude-1000/s/267841289826/scratchpad/graph-wt` (detached at `14674ae18`). The spec is under `graph-wt/shopfloor/`, because the worktree is of the whole repository.
- **Nothing committed.** One index change: `git add -N` (intent-to-add) on the two new files, so that `git diff` shows them.
- **How lines were checked.** Each line was run through `shop spec parse --form` in `graph-wt/shopfloor`.
  - Line files: `/tmp/claude-1000/s/267841289826/scratchpad/graphtest/a.txt` … `g.txt`.
  - Outputs: `/tmp/claude-1000/s/267841289826/scratchpad/graphtest/a.out`, `b.out`; the other rounds were read straight from the terminal.
- **`spec lexicon --check`:** passed, 809 terms, 0 problems.
- **`spec check`** (output in `/tmp/claude-1000/s/267841289826/scratchpad/graphtest/check.out`): 24 violations, all from the new operations having no lines yet (v_a1, v_m4, v_m7, v_pb1, v_pb2). The v_pb2 list is exactly the completeness list a graph needs: every outcome of `implementers.build/repair/correct` and `judges.judge` that no core line handles.
- **Not run:** none of the lines below was put into a capability file. So L1, L3 and v_pb2 were never run against them.

### Model sketch used

- **New driven port `agents`** (`spec/modules/agents.md`, `kind: port`):
  - `implementers.build(task, batch brief)`: done → the kept change | refused: open question
  - `implementers.repair(task, scenario, file)`: done → the fix | refused: open question
  - `implementers.correct(review finding, item)`: done → the fix | refused: open question
  - `judges.judge(batch step)`: done | refused: decision for the person
  - `object open question kind of question`
- **Changes in `execution.md`:**
  - the module imports `agents`
  - `review.verdict: approved | changes requested`
  - `review finding on → item`
  - `batch has → batch step`
  - `batch step holds → … | scenario`
  - `park(item, open question)`
  - submit's refusals gain `kept change conflicting`, `scenario of an item breaking`, `scenario breaking`
  - new `batches.brief(batch)`: done → the review folder
  - `reviews.review(proposed change, review folder)`; it was `review(change)`
  - `conclude` refused: `findings file unreadable`
- **Vocabulary** (`spec/vocabulary/agents.md`): the implementers service, the judges service, build, repair, correct, judge, open question, brief, verdict, approved, changes requested. In `execution.md`, review gets "Plural: reviews".
- **`spec/index.md`:** a row for the `agents` port.

### Every transition with its lines

"atom" means the response parsed to a plain event atom such as `finish(e2, …)`, not to `request(e2, O, …)`, because the act was said with no "with" parameter (language.md:1830). "req" means it parsed to `request(e2, O, …)` with `param`s.

| # | Transition | Line(s) tried (id: short form) | Result | Meaning / cause |
|---|---|---|---|---|
| 1 | open done → resume | T52a: When the batches service completes the request to open a batch, the batches service shall resume the batch. T52b: the same plus the r211 While guard | parses | `request(x2,batches.open)`, `complete`; response is the atom `resume(e2,…)` |
| 2 | prepare (poll/advance router) → resume | existing r211 | parses | router form; the edge exists only inside advance |
| 3 | resume done → build ×N, with brief | **T01a**: … shall build every task of the batch whose status is `running` with the batch brief of the batch. | **refused, CONSTRUCT** | "a request acts on one thing: … is a plural object of build" (b420) |
| | | T01b: While a task of the batch is `running`, … | refused, wording | R2: "the batch" has no antecedent (While came before the trigger's "a batch") |
| | | **T01c**: While a batch is `building` and a task of the batch is `running`, when the batches service completes the request to resume the batch, the batches service shall build the task with the batch brief of the batch. | **parses, req** | `request(e2, implementers.build, object: x2)`, `param(e2, batch brief, x5)`: one request per binding of x2, so the fan-out is implicit |
| | | T01d / T49a: … shall build every task of the batch [whose status is `running`]. | parses | `every [x6:task] scope build(e2,…)`: an atom with no parameters |
| 4 | build done → finish | T02a: When the implementers service completes the request to build a task, the batches service shall finish the task. T54a: with While building/running | parses, atom | `finish(e2, subject: batches, object: x3)` is not a request |
| | | T27a: … shall finish the task with nothing. T27b: … shall request the batches service to finish the task. | refused, CONSTRUCT | finish has no parameters, and there is no generic "request" verb |
| 5 | build refused (question) → park with the question | **T03a**: If the implementers service refuses the request to build a task of an item, then the batches service shall park the item with the open question. | **refused, CONSTRUCT** | "the open question" has no antecedent: the reply's content cannot be bound |
| | | T03b: … shall park the item. | parses, atom | the question is dropped |
| | | T03c: … shall park the item with an open question. | parses, req | `param(e2, open question, x6)`, but x6 is a fresh variable, not the reply's question |
| | | T03e: … refuses the request … and names an open question, then … | refused, CONSTRUCT | at "names": a reply trigger cannot say what it gave |
| | | T03d / T03g: While an open question on an item exists / a task has an open question … | refused, WORD | no relation question↔item/task; "open" lexes as the verb in a While |
| 6 | build failed → task `failed` (the dead edge made live) | T46a / T46b: When/If the implementers service fails the request to build a task …, the batches service shall set the status of the task to `failed`. | parses | `fail(e1,…)`, `initiates(status(x)=failed)`. `fail` is not a declared outcome of build, and the parser did not object |
| 7 | finish done, not the last → no submit | T04b: While a task of a batch is `running`, when the batches service completes the request to finish another task of the batch, the batches service shall not submit the batch. T55a | parses | negated atom |
| 8 | finish done, last task → submit (join) | **T04a**: While a batch is `building` and every task of the batch is `done`, when the batches service completes the request to finish a task of the batch, the batches service shall submit the batch. T23c: "no task … is `running`" | parses, atom | the join is a While over state plus the reply trigger |
| | | T23b: the same on the build reply | parses | |
| | | T23a: While every task of a batch is `done`, … | refused, wording | "every" scope gives no antecedent outside it; fixed by naming the batch first (T23b) |
| 9 | finish refused → repair with the refusal and failed tests | **T05a**: If the batches service refuses the request to finish a task, then the batches service shall repair the task with the refusal. | **refused** | at "refusal": repair has no refusal parameter (WORD), and the refusal is the reply's content (CONSTRUCT) |
| | | T05c: … refuses the request to finish a task and names a scenario, then … | refused, CONSTRUCT | at "names" |
| | | T05e: While a refusal of a task exists, … | refused, WORD | no refusal–task relation |
| | | **T05b**: While a scenario of an item breaks in the workspace of a task of the item, if the batches service refuses the request to finish the task, then the batches service shall repair the task with the scenario. **T05d**: the same for the layout-path reason, `with the Python file` | **parses, req** | `request(e2, implementers.repair, object: x3)`, `param(e2, scenario, x1)`. The reason is restated as its state cause, one line per reason |
| 10 | submit done → brief | T06a/T06f: When the batches service completes the request to submit a batch, the batches service shall brief the batch. | parses, atom | |
| | submit done → in-review (business state) | T45a: While a batch is `building`, when … completes the request to submit the batch, … shall set the status of the batch to `in-review`. | parses | T44a (in-review → in-review) also parses; L3 would likely refuse it, but that was not checked |
| 11 | brief done → review change | T06b/T06c (before the model change) | refused, WORD | `review(change)`: "may follow: change" |
| | | **T06d**: When the batches service completes the request to brief a batch, the batches service shall review the proposed change of the batch with the review folder of the batch. T06e: with a While on the review brief for the head | **parses, req** | `request(e2, reviews.review, object: x4)`, `param(e2, review folder, x5)` |
| 12 | submit refused (conflict) → repair task | **T07a / T48a**: If … refuses the request to submit a batch with the reason `kept change conflicting` / with the `kept change conflicting` reason, then … | **refused, CONSTRUCT** | at "with": a reply trigger takes no reason |
| | | T07d: … because a kept change conflicts …, then … | refused, CONSTRUCT | at "because" |
| | | T07b | refused, WORD | repair had no file parameter; added |
| | | **T07c**: While a kept change that cites an item in a batch touches a file and the kept change conflicts with another kept change, if the batches service refuses the request to submit the batch, then the batches service shall repair the task of the item with the file. | **parses, req** | `param(e2, file, x4)`; the reason is restated as state |
| 13 | submit refused (an item's scenario breaks) → repair | T08a: While a scenario of an item in a batch breaks in the workspace of the batch and no fix exists, if … refuses the request to submit the batch, then … shall repair the task of the item with the scenario. | parses, req | |
| 14 | submit refused (no item's scenario) → look at failure → judge | T09a: While … no scenario of an item … breaks …, if … refuses the request to submit the batch, then the batches service shall judge a batch step whose instruction is `look at failure`. | parses, atom | judge takes no parameters, so T09b (`judge a batch step with the scenario`) is refused, WORD |
| 15 | repair done (a fix exists) → submit again | T10a: When the implementers service completes the request to repair a task of an item in a batch, the batches service shall submit the batch. | parses, atom | |
| 16 | review done → conclude | T11a: When the reviews service completes the request to review a proposed change, the batches service shall conclude the review. T11b: "a review of the proposed change" | parses, atom | **"the review" binds by R2 to `of(x5, x3)`, any review of the proposed change, not the review the reply returned** |
| 17 | review done with verdict → route | T24b: When the reviews service completes the request to review a proposed change and returns a review whose verdict is `approved`, … | refused, CONSTRUCT | at "returns": no outcome payload |
| | | T24d: While a proposed change has a review whose verdict is `changes requested`, when the reviews service completes the request to review the proposed change, the batches service shall conclude the review. T24a: `approved` → merge | parses | the verdict is read from a kept review, not from the reply |
| 18 | conclude done, fix now → fix finding (and → `building`) | T12a: While the triage of a review finding of a review is … | refused, WORD | finding–review is "holds/in", not "of" |
| | | T12b / T12c / T12d / T12f | refused, WORD | "on an item" was missing, then misparsed; T12c/T12d give a misleading "the verb review is an action" |
| | | **T12g**: While a review holds a review finding on an item and the triage of the review finding is `fix now`, when the reviews service completes the request to conclude the review, the batches service shall correct the review finding with the item. | **parses, req** | `request(e2, implementers.correct, object: x2)`, `param(e2, item, x3)` |
| | | T13e / T43a: … shall set the status of the batch to `building` | parses | |
| 19 | conclude done, fix now, several findings at once (SKILL.md:42) | T22e: … shall correct every review finding in the review whose triage is `fix now` with the item. | refused, CONSTRUCT | b420, a plural object of a request |
| | | T22d: … shall correct every review finding in the review whose triage is `fix now`. | parses, atom | `every [x7] scope correct(e2,…)`, with no item parameter |
| 20 | conclude done, no fix now → awaiting-merge | T13a/T13b | refused, WORD | "of" for finding–review |
| | | T13c: While a batch is `in-review` and the batch has a proposed change and no review finding on the proposed change whose triage is `fix now` exists, when the reviews service completes the request to conclude a review of the proposed change, the batches service shall set the status of the batch to `awaiting-merge`. T13d | parses | `initiates(status(x1)=awaiting-merge)` |
| 21 | conclude refused → brief again | T17a: If the reviews service refuses the request to conclude a review of a batch, then the batches service shall brief the batch. | parses, atom | |
| 22 | correct done → submit, re-brief, re-review | T14a: When the implementers service completes the request to correct a review finding on the proposed change of a batch, the batches service shall submit the batch. | parses, atom | |
| 23 | re-review: fix now only if the fix's own change is wrong | T53a: While a review … holds a review finding on a fix … | refused, WORD | no finding → kept change relation |
| 24 | third review → park the items with open findings | T21a–T21h: "has three reviews", "three reviews … exist", "three review folders" | refused, WORD | "three" is not a determiner (only "two" or "at least N"); the message wrongly says "the verb review takes as its subject agent" |
| | | **T21i**: While a batch has at least three reviews and a review of the batch holds a review finding on an item and the triage of the review finding is `fix now`, when the reviews service completes the request to conclude the review, the batches service shall park the item with an open question. T21j: park every item in the batch | **parses** | `count at least 3 [x2: review]`; T21i is a req, T21j an `every` atom |
| 25 | failed task → park, via judge | T15a: While a task of an item in a batch is `failed`, when the batches service completes the request to resume the batch, the batches service shall judge a batch step whose instruction is `park item`. | parses, atom | |
| 26 | every item needs-input → abandon | T16a/T16b | refused, wording | "every" scope |
| | | T16c: While a batch is `building` and the status of every item in the batch is `needs-input`, when the batches service completes the request to park an item in the batch, the batches service shall abandon the batch. | parses, atom | |
| 27 | park done → resume | T26a: When the batches service completes the request to park an item in a batch, the batches service shall resume the batch. | parses, atom | |
| 28 | resume refused → judge | T18a: If the batches service refuses the request to resume a batch, then the batches service shall judge a batch step whose instruction is `prepare task`. | parses, atom | |
| 29 | judge done → advance; judge refused → ask the person | T31c: When the judges service completes the request to judge a batch step of a batch, the driver shall advance the batch. | parses, atom | T31a/T31b were refused (WORD: batch step had no batch relation; added) |
| | | T19a: … shall ask the open question. | refused, CONSTRUCT | no antecedent; the reply's content again |
| 30 | abandon done → stop | T25a: … completes the request to abandon a batch, … shall not resume the batch. | parses | |
| 31 | advance returned step → the agent node for its instruction (router to spokes) | T20a/T20b: When the batches service returns the request to advance a batch, the driver shall review … | refused, WORD | `review(change)` |
| | | T20c: While the instruction of a batch step is `review change`, when … returns the request to advance a batch, the driver shall review the proposed change … with the review folder of the batch. | parses | **x1 (the batch step) is free, not the step returned** |
| | | T20d: … returns the request … and the batch step holds a review folder. T20e: When the batches service returns a batch step whose instruction is `review change`, … | refused, CONSTRUCT | no payload binding |
| | | **Kept-artifact form**: T32b (`build task` → build the task with the batch brief), T33a (`review change` → review with the review folder), T34a (`fix finding` → correct the finding with the item), T36b (`finish task` → repair the task with the scenario), T38a (`fix task` → repair), T35a/T39a/T40a (`park item`, `look at failure`, `abandon batch` → judge the batch step), T37a (`stop` → the driver shall not advance the batch). Form: "While a batch has a batch step whose instruction is `X` and the batch step holds a Y, when the batches service returns the request to advance the batch, the driver shall …" | **all parse** | build, review, correct and repair are reqs with params; judge and advance are atoms. The step is any kept step of the batch, not the one returned |
| 32 | driver stop: 40 rounds | T28b/T28c/T28d ("forty", "ten batch steps"), T28e ("at least 40") | refused, WORD | there are no number words above ten and no digits |
| | | T28f: While a batch has at least ten batch steps, when the batches service returns the request to advance the batch, the driver shall not advance the batch. | parses | `count at least 10` |
| 33 | driver stop: 3 identical steps with nothing taken | T28a: While a dispatch of a batch is running for three batch steps, … | refused, CONSTRUCT | the language has no sequence of events and no identity between successive replies |
| 34 | reopen done → brief | T29a | parses, atom | |
| 35 | merged → measure | T30a: When the batches service completes the request to merge a proposed change of a batch, the measurement service shall measure the batch. | parses, atom | |
| 36 | base merge → in-review | not tried | WORD | no operation for the base merge |
| 37 | review done → advance (the hub) | T42a, T41b | parse, atom | |

### Missing constructs, ranked by how many transitions need them

#### 1. Bind what a reply returned, or what it refused with (the outcome's payload): about 17 transitions

**Needed by:**
- all 11 router instructions out of `advance` (#31)
- review → conclude *that* review (#16)
- verdict routing (#17)
- build refused → park with *its* question (#5)
- finish refused → repair with *its* refusal and failed tests (#9)
- judge refused → ask (#29)
- re-review triage (#23)

**Smallest change.** Make the reply trigger's `→` object a declared antecedent. Either:
- **(a)** an optional tail on `reply-trigger`, "… completes/returns the request to V a K **and returns a K2 [whose …]**", or "… refuses the request … **with an open question**". Its logical form is an atom `result(r, x)` (or `content(r, x)`) with x of the outcome's kind, which R2 then binds; or
- **(b)** R2 alone: after a reply trigger, "the K2" where K2 is the operation's outcome kind binds to `result(r, ·)` before any functional relation.

(a) is safer. Today T11a already binds "the review" through `of(review, proposed change)`, and (b) would silently change that reading.

**What parses today.** The kept-artifact While form: "While a batch has a batch step whose instruction is X and the batch step holds Y …", and for content, "an open question" left indefinite. What it costs a compiler:
- The step, review or question is not tied to the reply. Every kept step that matches fires, so the model needs a "current/newest step" notion, the way `head` exists for commits, or the history must be pruned.
- Every reply payload must be stored as an object with a relation to the batch.
- With an indefinite NP, the parameter is a fresh variable, so the compiler cannot wire the reply's output into the next request's input.

#### 2. A refusal's reason in a reply trigger: about 8 transitions

**Needed by:**
- finish refused, 4 reasons (#9)
- submit refused: conflict, item scenario, other scenario, plus task-not-done and the others (#12–14)
- resume refused (#28)
- conclude refused (#21)

**Smallest change.** Extend `reply-trigger`'s refuse form with "with the `<reason>` reason", the same NP shape r230 already uses in responses ("name … the `issue host denying access` reason"). Its logical form is `reason(r, "<reason>")`. `spec logic` would key `trig(R, reply(refused(Reason)), …)`, so L1 checks per reason, and v_pb2 would count a line per reason.

**What parses today.** A While that restates the refusal's state cause (T05b, T05d, T07c, T08a, T09a). What it costs:
- The cause is written twice, in the service's refuse line and in the graph line, and the two can drift apart.
- The compiler cannot map an edge to a declared reason without re-deriving it from state.
- Whether v_pb2 counts a plain refuse line as handling *each* reason is not stated clearly; language.md says "a refusal each of its reasons".

#### 3. A response that requests an operation with no parameters: about 15 transitions

**Needed by:** build→finish, submit→brief, repair→submit, correct→submit, review→conclude, park→resume, open→resume, the join→submit, needs-input→abandon, judge→advance, merge→measure, reopen→brief, conclude-refused→brief, and every `judge` edge (judge takes only its object).

**What happens today.** All of these parse, but as event atoms. So v_m7 and v_pb1 do not count them: the current check says "implementers.build: no core line requests it" even though T01d/T49a say "build". The logic does not mark them as requests.

**Smallest change.** In `response-request`, emit `request(e, O, subject, object)` whenever the verb names an operation, with or without "with" (language.md:1830 now says the opposite).

**Cost of leaving it.** Small for a compiler, which can map the atom's verb to its operation through the lexicon. The real loss is in the checks (v_m7, v_pb1, request-of-port counting) and in any rule that must tell "B is requested" from "B happens".

#### 4. A fan-out of requests that carry parameters: 2 transitions, both central

**Needed by:** resume → build every running task with the brief (#3), and correct every fix-now finding with its item (#19).

**Smallest change.** Lift b420 for a response request whose object is "every K …": logical form `every [x] … scope request(e, O, object: x) + param(e, P, f(x))`, with the parameter allowed to depend on x ("with the item of the review finding").

**What parses today.** The per-binding While (T01c, T12g): "While … a task of the batch is `running`, … shall build the task with the batch brief". What it costs:
- The fan-out is implicit in the rule's universal reading. The compiler must know that one line produces N parallel requests.
- Nothing marks the requests as one parallel set.
- The join cannot point back to "the requests of this fan-out".

#### 5. Join: 2 transitions, possible today

T04a and T23c ("While every task of the batch is `done` / no task is `running`, when … completes the request to finish a task …") express the join over state.

**Cost:**
- It depends on the finished task's own status effect already holding when the line is evaluated.
- There is no "the last of these replies" and no link to a particular fan-out (see 4).
- An execution context that keeps requests in flight would let a join say "no request to build a task of the batch is in flight". That needs a request-in-flight state, which grammar 4 lacks: requests are events, not kept things.

#### 6. A sequence of events: 1 transition

"Three identical steps with nothing taken" (#33) needs identity and order across replies. No construct exists, and time is deferred to b127.

This is arguably the execution context's guard and not a business line. The 40-round cap is only a WORD gap (see below): "at least ten" works.

### Word gaps (fixed by a model line or entry, not by the grammar)

- **Parameter names.**
  - `reviews.review(change)`: the parameter name blocked "with the review folder". Changed to `review(proposed change, review folder)`.
  - repair had no `file` parameter.
  - judge has no parameter at all.
  - nothing has a `refusal` parameter.
- **Relations:**
  - review finding → item ("on"; added)
  - review finding → kept change or fix (missing)
  - batch → batch step (added)
  - batch step → scenario (added)
  - question → item or task (missing)
- **Numbers:**
  - "three" and "forty" are not determiners; only "two", "at least/at most N" and "ten" work, e.g. "at least three reviews".
  - digits ("40") are not lexed.
  - For "three", the refusal message misleads: "the verb review takes as its subject agent".
- **Lexing clashes:**
  - "open question" lexes "open" as the verb in a While (T03g).
  - "an item cites the review finding" misparses "review" as a verb, because no cite frame takes a review finding (T12c, T12d). The message ("the verb review is an action") misleads.
- **Fixed outcome kinds:**
  - an agent's "question" had to be modelled as `refused: open question`.
  - the verdict had to become an attribute `review.verdict`.
  - the parser accepts a `fail` reply on `implementers.build`, which declares no fail outcome.

### Observations for the compiler

- **The doer.** A response request's doer is the line's subject ("the batches service shall build …" or "the driver shall build …"). Neither says "the execution context". If requests in flight are kept by a separate context, the lines need a declared requester. "the driver" works today (`actor the driver`).
- **Determinism.** Routing determinism now rests on disjoint While guards. L1 only refuses opposite demands. For example, T12g and T13e both fire on one conclude reply, which is compatible and intended. `pick`'s priority order (batch_next.py:107-133) has no counterpart in the lines, so overlapping guards would make two edges fire at once with no clash reported.
- **Not checked.** L3 on the status lines (e.g. T44a, in-review → in-review) and the full v_pb2 closure were not checked, because no line was laid into a capability.

### Appendix: `git diff --stat`

```
 shopfloor/spec/index.md                |  1 +
 shopfloor/spec/modules/agents.md       | 23 +++++++++++++++++++++++
 shopfloor/spec/modules/execution.md    | 16 ++++++++++------
 shopfloor/spec/vocabulary/agents.md    | 21 +++++++++++++++++++++
 shopfloor/spec/vocabulary/execution.md |  2 +-
 5 files changed, 56 insertions(+), 7 deletions(-)
```

### Appendix: full diff of spec/

```diff
diff --git a/shopfloor/spec/index.md b/shopfloor/spec/index.md
--- a/shopfloor/spec/index.md
+++ b/shopfloor/spec/index.md
@@ -56,6 +56,7 @@
 | analysis | module | toolchain, code-analysis, feature-reading |
 | upgrades | module | upgrades |
 | registry | port | contract-registry |
+| agents | port | |
diff --git a/shopfloor/spec/modules/agents.md b/shopfloor/spec/modules/agents.md
new file mode 100644
--- /dev/null
+++ b/shopfloor/spec/modules/agents.md
@@ -0,0 +1,23 @@
+---
+id: module/missingmass.io/shopsystem/shopsystem-bdd/agents
+kind: port
+imports: [execution, specification, tracking]
+---
+
+# Agents
+
+## Purpose
+
+The agents a batch dispatches, reached through a driven port: an implementer that builds or repairs a task or corrects a review finding, and a judge that takes a batch step that needs judgement.
+
+```model
+service implementers
+  operation build(task, batch brief)  outcomes: done → the kept change | refused: open question
+  operation repair(task, scenario, file)  outcomes: done → the fix | refused: open question
+  operation correct(review finding, item)  outcomes: done → the fix | refused: open question
+
+service judges
+  operation judge(batch step)  outcomes: done | refused: decision for the person
+
+object open question kind of question
+```
diff --git a/shopfloor/spec/modules/execution.md b/shopfloor/spec/modules/execution.md
--- a/shopfloor/spec/modules/execution.md
+++ b/shopfloor/spec/modules/execution.md
@@ -1,7 +1,7 @@
-imports: [tracking, specification, upgrades, measurement, analysis]
+imports: [tracking, specification, upgrades, measurement, analysis, agents]
@@ -12,12 +12,14 @@
 object review kind of text
+  attributes: verdict: approved | changes requested
   relations: holds → review finding (many)
   relations: holds → reply (one)
 
 object review finding kind of text
   attributes: grade: Critical | Important | Minor; triage: fix now | observation | drop
   relations: on → proposed change (many)
+  relations: on → item (many)
@@ -41,6 +43,7 @@ object batch kind of file
   relations: has → test run (many)
+  relations: has → batch step (many)
@@ -70,8 +73,8 @@ service batches
-  operation park(item)  outcomes: done
-  operation submit(batch)  outcomes: done → the proposed change | refused: task not done, kept change citing no item, batch with no base merge
+  operation park(item, open question)  outcomes: done
+  operation submit(batch)  outcomes: done → the proposed change | refused: task not done, kept change citing no item, batch with no base merge, kept change conflicting, scenario of an item breaking, scenario breaking
@@ -81,10 +84,11 @@ service batches
   operation advance(batch)  outcomes: returned → the batch step
+  operation brief(batch)  outcomes: done → the review folder
 
 service reviews
-  operation review(change)  outcomes: done → the review
-  operation conclude(review)  outcomes: done
+  operation review(proposed change, review folder)  outcomes: done → the review
+  operation conclude(review)  outcomes: done | refused: findings file unreadable
@@ -131,7 +135,7 @@ object batch step
-  relations: holds → task | batch brief | review folder | findings file | review finding (many)
+  relations: holds → task | batch brief | review folder | findings file | review finding | scenario (many)
diff --git a/shopfloor/spec/vocabulary/agents.md b/shopfloor/spec/vocabulary/agents.md
new file mode 100644
--- /dev/null
+++ b/shopfloor/spec/vocabulary/agents.md
@@ -0,0 +1,21 @@
+---
+id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/agents
+kind: vocabulary
+module: agents
+---
+
+# The words of agents
+
+## Terms
+
+- **the implementers service** (proper noun) → service implementers. The agents that write a batch's code: each builds a task, repairs a task or corrects a review finding, whichever adapter dispatches them.
+- **the judges service** (proper noun) → service judges. The agent that takes a batch step that needs judgement: a park, an abandon or a look at a failure.
+- **build** (verb, action) → operation implementers.build. An implementer writes a task's code in its workspace, with the batch brief, and commits it citing the task's item. Forms: builds, built. Frame: <actor> builds <task>.
+- **repair** (verb, action) → operation implementers.repair. An implementer changes a task's code so that a scenario that broke succeeds. Forms: repairs, repaired. Frame: <actor> repairs <task>.
+- **correct** (verb, action) → operation implementers.correct. An implementer commits a fix for a review finding whose triage is fix now. Forms: corrects, corrected. Frame: <actor> corrects <review finding>.
+- **judge** (verb, action) → operation judges.judge. A judge decides what a batch step that needs judgement calls for and does it. Forms: judges, judged. Frame: <actor> judges <batch step>.
+- **open question** (noun) → object open question. The one question an implementer answers with in place of commits, when it cannot build a task without the person. Plural: open questions.
+- **brief** (verb, action) → operation batches.brief. The batches service writes a review folder for the head of a batch, holding a review brief. Forms: briefs, briefed. Frame: <actor> briefs <batch>.
+- **verdict** (attribute) → attribute review.verdict. What a review concludes of a proposed change.
+- **approved** (adjective) → value review.verdict approved.
+- **changes requested** (noun) → value review.verdict changes requested.
diff --git a/shopfloor/spec/vocabulary/execution.md b/shopfloor/spec/vocabulary/execution.md
--- a/shopfloor/spec/vocabulary/execution.md
+++ b/shopfloor/spec/vocabulary/execution.md
@@ -8,7 +8,7 @@
-- **review** (noun) → object review. A reviewer's reading of commits against the spec and the repository's rules, written as graded findings: a pull request review or an architecture review.
+- **review** (noun) → object review. A reviewer's reading of commits against the spec and the repository's rules, written as graded findings: a pull request review or an architecture review. Plural: reviews.
```
## 4. Verification

## Checking the drafter's grammar 4 lines for the batch graph

Several of the refusals the drafter called missing constructs are really missing words. A model line and a vocabulary entry fix them, as long as the reply's content is needed only in the **response**. What is still missing is narrower than the drafter said: reading the reply's content in a **guard** (a While or the trigger). Many lines the drafter reported as parsing turn out to mean something weaker than an edge, and there are several mistakes in the table.

Worktree changes made for testing, all now removed:
- `execution.md`: `object review` gets `relations: answers → request (one)`, and `object batch step` gets the same.
- `agents.md`: `object open question` gets the same relation.
- `specification.md`: `object scenario` gets `relations: explains → request (many)`.
- `vocabulary/execution.md`:
  - **answer** (verb, state) → relation review.answers, with frames `<review|open question|batch step> answers <request>`.
  - **explain** (verb, state) → relation scenario.explains, with frame `<scenario> explains <request>`.
- After these, `spec lexicon --check` passed: 810 terms, 0 problems.

| transition | drafter verdict | my verdict | evidence |
|---|---|---|---|
| #16 review done → conclude *that* review | parses, but the review is not tied to the reply | **missing WORD** (fixed) | "When the reviews service completes the request to review a proposed change, the batches service shall conclude a review that answers the request." gives `answer(subject: x5, object: x2)`, where x2 is the replied request. It stays an atom, `conclude(e2…)`, not a request (see #3). |
| #5 build refused → park with *its* question | CONSTRUCT | **missing WORD** (fixed) | "…shall park the item with an open question that answers the request." gives `request(e2, batches.park, object: x4)`, `param(e2, open question, x6)` and `answer(x6, x2)`. The reply's question is wired into park's input. |
| #29 judge refused → ask | CONSTRUCT | **missing WORD** (fixed), still an atom | "…then the driver shall ask an open question that answers the request." gives `ask(e2, …, x5)` and `answer(x5, x2)`. |
| #9 finish refused → repair with *its* refusal | CONSTRUCT plus WORD | **content: missing WORD; picking by reason: CONSTRUCT** | "If the batches service refuses the request to finish a task, then the batches service shall repair the task with a scenario that explains the request." gives a request with `param(e2, scenario, x4)` and `explain(x4, x2)`. The line still cannot say which refusal reason it handles, and nothing carries the failed tests or the refusal text. |
| #31 router: advance returned → agent node | CONSTRUCT | **binding the step: WORD; routing by its instruction: CONSTRUCT (confirmed)** | "…the driver shall judge a batch step that answers the request" parses. A guard on the returned step's instruction does not. A While comes before the trigger, so "this request" there is the indexical `x5: "the request the trigger makes"`, a different referent from the replied request x2. A relative clause inside the trigger ("advance a batch that has a batch step that answers the request") parses, but binds the same indexical, not x2. This is a silent trap. "When …, while …" is refused at "while". |
| #17 verdict routing | CONSTRUCT | **CONSTRUCT (confirmed)**; T24a is weaker than reported | A trigger cannot be joined to a second clause: "…and the reviews service returns…" is refused at "returns". In "and a review whose verdict … answers", the "and" is read as joining two objects of "review", then refused because "answers" is a state. W3 shows the same indexical trap. **T24a's form: `verdict(x1)=approved` on a review x1 unrelated to the proposed change**, so it fires on any approved review anywhere. T24d at least ties the review to the proposed change. |
| #12–14, 21, 28 refusal reason in the trigger | CONSTRUCT | **CONSTRUCT (confirmed)** | "for the `…` reason", "and names the `…` reason" and "with the `…` reason" are refused at "for", "names" and "with". A While cannot reach the replied request, for the reason given under #31. No word fix found. |
| #3 response request with no parameters | CONSTRUCT | **CONSTRUCT, but a word workaround exists for operations that have a parameter** | language.md:1830 says by design that such a response stays an event atom. "…shall park the item without an open question." gives `request(e2, batches.park…)` and `noparam`, so it is counted as a request. Operations whose only input is their object cannot be written this way: finish, submit, brief, resume, conclude, advance, judge, merge, abandon. |
| #4 fan-out with parameters (#3, #19) | CONSTRUCT | **CONSTRUCT (confirmed)** | T01a and T22e are refused under b420. language.md:1900 says to name the collection "by its frame's own words", for example `Frame: <actor> builds the tasks of <batch>`. That frame would need its own batch-level operation: one request, not N requests of `build`, so it is not a faithful fix. |
| T01c per-binding While | parses, req | **parses**; the fan-out is implicit | One rule fires for each running task x2 of x1. **T01e (no While) is wrong**: `[x4: task]` is a new or any task in the response (R1), so it describes one request, not one per running task. |
| T01d / T49a / T22d `every` | parses, atom | **an atom, not requests** | `every [x] scope build(e2…)` with no params. The brief and item inputs are lost, and v_m7 does not count it as a request. |
| T02a, T06a/f, T10a, T14a, T17a, T26a, T29a, T30a, T31c, T41b, T42a, T52a | parse, atom | **weaker than an edge** | The trigger is a real node outcome, a reply on a request. The effect is an event atom, not a request of B (the #3 gap). |
| T04a / T23b / T23c join | parses | **parses, but it is a state guard, not a join over replies** | It relies on `every task done` or `no task running` already holding. In batch.js the join is `parallel(...)` waiting for every build reply, which is a different trigger (see the missed edges below). |
| T05b, T05d, T07c, T08a, T09a | parse, req | **parse, weaker** | Each reason is restated as kept state, with no tie to the refusal. **T09a's step `[x8: batch step]` with `instruction=look at failure` is new or any step in the response, unrelated to the batch.** T15a and T18a have the same flaw. |
| T06d / T06e brief → review | parses, req | **a real edge** | `request(e2, reviews.review)` with `param(review folder, x5)` of the batch. This one is good. |
| T11a / T11b | parses, flaw noted | **confirmed** | `of(x5, x3)` means any review of the change; the "answers" form above fixes it. |
| T12g / T22c fix now → correct | parses, req | **T12g is a req and good. T22c (and T12e) have `[x6: item]` free in the response**, so the item parameter is a new or any item. | Form output. |
| T13e / **T43a** → `building` | "both set `building`" | **T43a is wrong**: it gives `initiates(status(x2) = in-review)`, not `building` | Form output. T43a is a self-loop on in-review, the same issue the drafter raised for T44a. |
| T13c / T13d → awaiting-merge | parses | parses | The guard is a "no fix now" box. It is fine as a business-state line. |
| T20a / T20b | refused, WORD | **T20a PARSES now**, with no guard at all | After the model change, any advance return leads to "review the proposed change". It is unsafe because it fires for every step. T20b/T20c guard on any batch step x1 in the world, not even one of the batch. |
| T32b–T40a kept-step router | all parse | parse, **weaker** | A step `x2` of the batch with that instruction exists, not the step that was returned. Stale steps fire, so this needs a "newest step" notion. |
| T21i / T21j third review → park | parses | parses, **weaker** | T21i's `[x9: open question]` is new, so no question is wired in. T21j is an `every` atom. |
| #6 build failed → `failed` | parses | **confirmed**, and it is a checker gap | `fail(e1, …)` on `implementers.build`, which declares no fail outcome. |
| #32 40 rounds | WORD; T28f "at least ten" | **the gap is not a word gap** | Rounds are not kept batch steps. batch.js counts `round > 40` in the execution context. Counting kept steps differs from counting rounds and needs a different number (10 is not 40). |
| #33 three identical steps | CONSTRUCT | **confirmed**, and it belongs to the execution context | batch.js keeps `same`/`last` per round. |

**Corrections**

1. "Bind what a reply returned" (construct 1) mostly comes down to words. A state relation `<K> answers <request>`, used in the **response**, ties the reply's output to the next request's input (#5, #16, #29, the reply part of #9, and the step binding in #31). What is really missing is narrower: the replied request is not reachable from a guard, because a While or a relative clause inside the trigger binds the indexical "the request the trigger makes", not the replied request. That still blocks verdict routing (#17), instruction routing (#31) and re-review triage (#23).
2. Construct 2 (refusal reason) and construct 4 (fan-out with parameters) are confirmed missing. Construct 3 has a partial word workaround ("without a <param>") for operations that have parameters.
3. Several lines reported as parsing mean less than claimed:
   - T24a: the review is unrelated to the proposed change.
   - T20a: no guard at all.
   - T20b/T20c: a free step.
   - T09a, T15a, T18a: the judged step is new and unrelated to the batch.
   - T01e: a single request on an arbitrary task.
   - T22c/T12e: a free item.
   - T21i: a free question.
   - T43a: sets `in-review`, not `building`.
4. Edges missing from the inventory, compared with `/home/vscode/shopsystem-bdd/shopfloor/plugin/workflows/batch.js`:
   - **The hub.** `advance` is itself an agent node, a runner whose model comes from `agent models` (i1224). Every agent node goes back to advance and its reply is ignored: build, repair, correct, judge, and conclude after review. The inventory has correct→submit and repair→submit as direct edges, and has no correct→advance, repair→advance or conclude→advance.
   - **Review → conclude.** These are two nodes. The pr-reviewer runs first; then a runner finds the reviewer's transcript and runs `work batch reviewed --reply <transcript>`. So conclude has the reply/transcript as an input, which `conclude(review)` lacks. "Not saved" or "no transcript" is an error-terminal edge (throw).
   - **Error edges.** Advance or the reviewer returning nothing throws. `printed.errors` is logged and the run continues.
   - **Routing in batch.js differs from the drafter's router:**
     - `fix task` goes to the **judge** (T38a sends it to repair).
     - `finish task` with no `refused` goes to the judge.
     - `prepare task` and `submit batch` go to the judge (the else branch).
     - Only `finish task` with `refused` goes to repair, and its inputs include the refusal text, `failed tests` and the batch brief.
   - **The build join** is "every parallel build reply has come back", then advance. That is a join over requests in flight, not over task status.
   - **Every agent node takes a model input** (`step['agent model']`).
   - **Merged → measure (#35)** is the session's step after the merge, not part of the batch graph.
   - **Priority order is lost.** `pick` (batch_next.py:107-133) gives an order: stop, then in-review→review change, then abandon, fix finding, park item, finish task, build task, prepare task, fix task, look at failure, submit batch. Lines with disjoint While guards do not express this order.
5. The drafter's `spec parse` command path needs `shopfloor/` inside the worktree (`graph-wt/shopfloor/plugin/scripts/shop`). `graph-wt/plugin/...` does not exist.

The worktree is removed, and `/home/vscode/shopsystem-bdd` `main` is clean. My test lines and their full outputs are kept in:
- `/tmp/claude-1000/s/267841289826/scratchpad/v/h.txt`
- `/tmp/claude-1000/s/267841289826/scratchpad/v/i.txt`
- `/tmp/claude-1000/s/267841289826/scratchpad/v/all.out` (all 135 of the drafter's lines rerun)
