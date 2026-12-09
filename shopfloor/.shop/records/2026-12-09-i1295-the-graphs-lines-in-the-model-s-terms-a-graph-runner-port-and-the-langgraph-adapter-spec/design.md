---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-09-i1295-the-graphs-lines-in-the-model-s-terms-a-graph-runner-port-and-the-langgraph-adapter-spec
kind: design
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-09
---

# i1295: the graphs lines in the model's terms, a graph runner port and the LangGraph adapter spec

## The question

The graphs capability's lines r27-r64 (batches 292-303, and the unbuilt lines of i1275, i1284 and i1294) say what a
compiled execution graph does in a target's and a runtime's words: the langgraph target, a program and the program
runtime, node bindings to script commands and plugin agents, the permission mode and allowed tools of `claude -p`, a
read binding's reply path, and `work batch status --json` in given data. The person: "I also see command and program
terminology getting into the requirements. This is starting to bind us to implementation" (quote-237), and "Rewrite
first. If we take these things out of the requirements lines, is there no good place for them in the system? Are we
trying to deal with a gap, or did the specification writing get sloppy?" (quote-238).

## The answer to quote-238: both, and mostly sloppy

- **One gap in the model.** Nothing in the model ran an operation's graph. The graph target compiles a graph and
  batches r259-r285 say each transition of the batch's graph, but no service said what a run does: which node is
  requested next on an outcome, a reason or a condition, how a fan-out and a forwarded thing are taken, what a run
  keeps and when it is refused. The only runner was the LangGraph program, so these facts were written against it
  ("the program runtime shall ..."). Fixed by a driven port, the graph runner (decision 0189).
- **A second gap, hidden the other way.** The review loop needed "this finding is dealt with", which the model had no
  word for; i1285's answer put it in the adapter's read (only open findings). Fixed by a finding status, open or
  corrected (decision 0190).
- **Everything else was sloppy writing.** What runs a node, the Claude CLI's flags, an agent's prompt, how a
  condition's things are read, graph.toml's form: each had a home by decisions 0123/0135 (an adapter is a nested
  context with its own spec), 0124 (mechanisms live in adapter decisions), 0125 (which adapter is wired in is an
  adr) and 0187 (every system reached through an API is a provider described from the adapter's side). That home had
  never been used (quote-239: the first live adapter spec is batch-306's file store), and the experiment's needs
  (i1265 run 1's defects) were written straight into requirement lines, one defect at a time.

## Where the line falls (decision 0189)

A fact that would change if LangGraph were replaced by another runner, or `claude -p` by another way of starting an
agent, is the LangGraph adapter's. A fact every runner must keep is a line of the graph runner port. No graphs line
names a compile target product, a runtime, a command, an agent, a CLI option or a binding.

- Core, specification service: compiling a graph with the graph target (r1-r26, r36-r38), the gherkin target (r15,
  r46, r47), and the referent check on a graph declaration (r43, moved onto the graph target).
- Core, the graph runner port (new module `graph-runner`, kind: port): `run(graph, shared referent, trigger
  referent) by the person`; what a run takes, keeps and refuses.
- The LangGraph adapter spec, `adapters/langgraph/` (kind: adapter, id `.../shopsystem-bdd/adapter/langgraph`):
  realises the graph runner's lines through three providers, each contract from the adapter's side (0187):
  LangGraph (described, not run), the Claude CLI (run against the installed CLI: it surprised us), and the shop's own
  commands (as cli.toml binds them; their envelope per 0156). Its adapter decisions: the state graph written by the
  langgraph target (a target the adapter adds to the compiler; the core's are gherkin and graph) and run with
  python3; a service node runs its bound command; an agent node runs `claude -p` isolated with the permission mode
  and allowed tools graph.toml grants, outcome from the final JSON result; an agent's prompt; how a condition's
  things are read (read binding, the run's thing, the reply path).
- graph.toml stays at `spec/adapters/graph.toml` beside cli.toml; its form and words (node binding, read binding,
  script command, plugin agent, permission mode, allowed tool, contract line, the graph adapter contract form) move
  from the specification module to the adapter spec's model.

## Per-line classification

Class: (a) already in model terms, kept; (b) model behaviour in runtime words, rewritten (a new line retires it);
(c) mechanics, retired from the capability and carried by the LangGraph adapter spec or graph.toml.

| id | class | gap or sloppy | gist | goes to |
|---|---|---|---|---|
| r27 | c | sloppy | a program holds a node per requested operation: r23 restated of a program | retired, i1318 |
| r28 | c | sloppy | a program holds a transition per member line: r25 restated | retired, i1318 |
| r29 | b | gap | the run takes a transition on the outcome its trigger names | graph runner T1, i1295 |
| r30 | b | gap | the run takes a transition on the refusal reason | graph runner T2, i1295 |
| r31 | c | sloppy | a service node invokes its script command | adapter realisation + adr 0002, i1318 |
| r32 | c | sloppy | an agent node invokes its plugin agent | adapter realisation + adr 0003, i1318 |
| r33 | c | sloppy | an operation with no node binding refused | adapter's compile refusal, i1318 |
| r34 | b | gap | the run takes a transition only while its condition holds | graph runner T3/T4, i1295 |
| r35 | c | sloppy | a condition's attribute no read binding supplies refused | adapter's compile refusal, i1318 |
| r36 | a | - | a member line reaching an outcome reaches its exit node | kept |
| r37 | a | - | an outcome no member line reaches is a missing exit | kept |
| r38 | a | - | an exit node for each outcome | kept |
| r39 | b | gap | the condition is of the thing the run's request names | graph runner T3 (binds, satisfies), i1295 |
| r40 | c | sloppy | a graph.toml line out of form refused | adapter (graph.toml form), i1318 |
| r41 | c | sloppy | (i1275, unbuilt) a cmp2 condition evaluated | adapter, i1275 reshaped after i1318 |
| r42 | c | sloppy | (i1275, unbuilt) a cmp2 attribute with no read binding refused | adapter, i1275 reshaped after i1318 |
| r43 | b | sloppy | a member's shared referent the operation does not take refused | same check on the graph target, i1318 |
| r44 | b | gap | a run without the shared referent refused | graph runner, i1295 |
| r45 | c | sloppy | a read binding supplying nothing refused | adapter (graph.toml form), i1318 |
| r46 | a | - | gherkin target with an operation refused | kept |
| r47 | a | - | gherkin target in the Mermaid format refused | kept |
| r48 | c | sloppy | an agent node grants a permission mode | adapter adr 0003 + Claude CLI contract, i1318/i1319 |
| r49 | c | sloppy | an agent node grants allowed tools | adapter adr 0003 + Claude CLI contract, i1318/i1319 |
| r51 | b | gap | a forwarding transition's node acts on the thing the node it leaves acted on | graph runner, i1295 |
| r52 | c | sloppy | a compiled transition holds the fan-out | retired (behaviour in r54's rewrite), i1318 |
| r53 | c | sloppy | a compiled transition forwards its referent | retired (behaviour in r51's rewrite), i1318 |
| r54 | b | gap | a fan-out runs its node once per thing | graph runner, i1295 |
| r55 | c | sloppy | an agent prompt holds the previous node's reply | adapter adr 0004, i1318 (0186: the state relation is the member line's) |
| r56 | c | sloppy | an agent prompt holds each referent its operation takes | adapter adr 0004, i1318 |
| r57 | b | gap | a node outcome no transition takes refuses the run, naming the node runs | graph runner, i1295 |
| r58 | b | gap | a fan-out without its trigger referent refuses the run | graph runner, with i1294's node runs, i1295 |
| r59 | b | gap | a fan-out over no thing refuses the run | graph runner, with i1294's node runs, i1295 |
| r60 | b | gap | (i1294, unbuilt) r58 naming the node runs | folded into r58's rewrite, i1295 |
| r61 | b | gap | (i1294, unbuilt) r59 naming the node runs | folded into r59's rewrite, i1295 |
| r62 | c | sloppy | (i1284, unbuilt) a read object lacking a supplied attribute refused | adapter, broken per 0115, i1320 |
| r63 | c | sloppy | (i1284, unbuilt) a read binding read with the run's thing | adapter, i1320 |
| r64 | c | sloppy | (i1284, unbuilt) the objects at the read binding's reply path | adapter, i1320 |

r50 is retired already.

## The rewritten lines (b), checked with spec parse

Each was parsed, with `--form`, against the model lines and terms it needs, added to a working copy and reverted
(no item carries lines; the shaping wave writes them from the notes). The words they need:

- port module `graph-runner` (kind: port): `service graph runner`, `operation run(graph, shared referent, trigger
  referent) by the person  outcomes: done | refused: shared referent the request does not name, graph node outcome no
  graph transition takes, trigger referent the request does not name, fan-out with no read object`;
- `graph` has → node run (many); `node run` for → graph node (one), takes → read object (one), has → operation
  outcome, replied reason (one, optional), cost; `shared referent` satisfies → precondition (many);
- vocabulary: **the graph runner** (proper noun); **run** (verb, action) → graph runner.run, `<actor> runs <graph>`;
  **satisfy** (verb, state) → shared referent.satisfies; node run, read object, bind, forward and end with glossed
  again without program, read binding, script command or plugin agent.
- execution: review finding `status: open | corrected` with its lifecycle; **status**, **open**, **corrected** for it.

Graph runner (i1295):

- T1 (r29): While a graph node has a node run that has an operation outcome and a graph transition that leaves the
  graph node holds the operation outcome and the graph transition holds no precondition and the graph transition
  reaches another graph node, when the person runs a graph that holds the graph transition, the graph runner shall
  keep a node run of the graph node.
- T2 (r30): the same with "a node run that has a replied reason ... holds the replied reason".
- T3 (r34, r39): While a graph node has a node run that has an operation outcome and a graph transition that leaves
  the graph node holds the operation outcome and the graph transition binds a shared referent and the graph
  transition holds a precondition that the shared referent satisfies and the graph transition reaches another graph
  node, when the person runs a graph that holds the graph transition with the shared referent, the graph runner shall
  keep a node run of the graph node.
- T4 (r34): its negative; parsed as "While a graph transition binds a shared referent and the graph transition holds a
  precondition that the shared referent does not satisfy and the graph transition reaches a graph node, when the
  person runs a graph that holds the graph transition with the shared referent, the graph runner shall not keep a
  node run of the graph node." The shaper scopes it so another transition reaching the same node is not contradicted.
- r54: While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and
  the fan-out holds a read object, when the person runs the graph, the graph runner shall keep a node run of the
  graph node that takes the read object.
- r51: While a graph holds a graph transition that forwards a forwarded referent and the graph transition leaves a
  graph node that has a node run that takes a read object and the graph transition reaches another graph node, when
  the person runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
- r44: While a graph holds a graph transition for a requirement and the graph transition binds a shared referent, if
  the person runs the graph without a shared referent, then the graph runner shall refuse the request and name the
  requirement and the shared referent.
- r57: While a graph holds a graph node that ends with an operation outcome and no graph transition that leaves the
  graph node holds the operation outcome, if the person runs the graph, then the graph runner shall refuse the request
  and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run
  of the graph and the cost of every node run of the graph.
- r58 (with i1294): While a graph holds a graph transition that holds a fan-out and the graph transition reaches a
  graph node and the fan-out holds a trigger referent, if the person runs the graph without a trigger referent, then
  the graph runner shall refuse the request and name the graph node, the trigger referent, every node run of the
  graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
- r59 (with i1294): the same for "the fan-out holds no read object", naming the graph node and the fan-out.

Graph target (i1318):

- r43: While a graph declaration of an operation holds a requirement in a specification and the requirement has a
  shared referent that the operation does not take, if the person compiles the specification with the graph target
  and the operation, then the specification service shall refuse the request and name the requirement and the shared
  referent.

The review loop (i1316, decision 0190), replacing batches r281 and r282:

- While a review finding on the proposed change of a batch is `open` and the triage of the review finding is `fix
  now`, when the reviews service completes the request to conclude a review of the batch, the driver shall correct the
  review finding.
- While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now` is
  `open`, when the reviews service completes the request to conclude a review of the batch, the batches service shall
  complete the request to run the batch.
- When the implementers service completes the request to correct a review finding, the batches service shall set the
  status of the review finding to `corrected`.

## The work, one batch each, in dependency order

1. **i1295** (retitled) the graph runner port and its lines; retires r29, r30, r34, r39, r44, r51, r54, r57, r58,
   r59; i1294 merged in.
2. **i1316** a review finding's status; retires batches r281, r282. Independent of 1.
3. **i1317** the LangGraph adapter spec written by hand in the file store's form: index, restated port and provider
   modules, three provider contracts, realisation lines of a run, adapter decisions 0001-0004. After 1.
4. **i1318** the langgraph-target lines retired into the adapter spec, r43 onto the graph target, the program's
   words and graph.toml's form leave the specification module. After 3.
5. **i1319** the Claude CLI's contract run against the installed CLI. After 3.
6. **i1320** reads with the run's thing and a reply path, as adapter lines and graph.toml keys; i1284 merged in.
   After 4.

Also: i1275 (cmp2, its lines in the program's words) reshaped in the adapter after i1318; i1292 after i1295; i1293
after i1317; i1280 after i1318; i1265 (the side-by-side experiment) after i1320 in place of i1284.

## The adapter-spec gaps this design meets

Designed around as the file store was, none blocking: no command writes an adapter spec (b976, written by hand); a
cited standard has no key (i1307, LangGraph's and the Claude CLI's versions go in comments); realisation lines cannot
request providers' operations from their contracts (i1308, restated modules); the parent's port is restated (i1309);
spec check passes an adapter spec with no realisation lines (b551); a third-party provider's own id (i1312, under the
product's id for now). One more to watch: the shop's own commands are a provider that is this context itself, whose
contract cannot be obtained with spec obtain (it refuses a context that is not an upstream); i1317 writes it by hand
from cli.toml and files an item if spec check refuses a provider that is the adapter's own parent.

## Calls made without the person

- `spec compile --target langgraph` and the `python3 <file>` run stay as they are: the langgraph target becomes the
  adapter's contribution to the compiler, not a compile target of the core's model, and graph runner.run stays
  unexposed in cli.toml, as program runtime.run is today. No CLI change.
- The four compile refusals the adapter keeps (no node binding, no read binding, contract line out of form, read
  binding supplying nothing) stay refusals of the compile with today's reasons; a missing attribute in a read at run
  time (i1284's r62) fails the run as broken (0115).
- "read object" and "node run" are kept as words with their glosses rewritten, rather than new words.
- The run's lines go in a new port capability, graph-runner, not in graphs, since the adapter spec realises a port's
  lines (0135, the notes example's note-storage).
