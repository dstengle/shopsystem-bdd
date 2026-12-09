---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-309/review-1
kind: review
batch: batch-309
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/331
head: a6e52abbfa7d2c503c572769aaadbb38facf6cf3
range: cc9a1d7989652e853dba0e54113585e32cca3faa..a6e52abbfa7d2c503c572769aaadbb38facf6cf3
result: clean
---

# batch-309 review 1

## Verdict

The batch builds i1317. I found nothing to fix now; there are three observations.

- **Adapter spec contents:** it adds the adapter spec, three provider contracts, the restated port and provider modules, the vocabulary, seven realisation lines with their generated feature, and the four adapter decisions.
- **Notes followed:** the `uses:` entries, the providers and the versions follow the item's notes.
- **Decisions match the code:** I read adapter decisions 0002, 0003 and 0004 against `plugin/scripts/spec_program_runtime_nodes.py`. The `--json` envelope, the first error's reason, a reply that is no envelope being `broken`, `claude -p` with `--setting-sources ""`, `--plugin-dir`, `--agent`, `--permission-mode` and `--allowedTools`, `total_cost_usd`, the 3600-second timeout followed by `terminate`, and the prompt built per node all match.
- **The `adapter_uses.py` change:** the `PORT_OP` change lets a port service named with spaces be read, as the model names it (`graph runner.run`). It is in the brief's chore files and comes with a new test. No existing test was removed or weakened.
- **Rules:** no Python file was added, moved or split, so the code map does not apply. Every run passed, and so did the base. The change is 640 lines, under the limit of 1000.

## Findings

### f1 Minor observation: adapter decision 0003 leaves out the case where an agent's reply is kept as a findings file
- item: i1317
- where: adapters/langgraph/adr/0003-an-agent-node-prompts-its-plugin-agent-through-claude-p-isolated.md:20
The decision says the node run's outcome is that of the last JSON object holding `outcome` in `result`, and that a reply with no such object is `broken`. That is not what the code does when a node has `keep` (the reviewer's node after a review brief), in `plugin/scripts/spec_program_runtime_nodes.py:63-64` and `kept` at lines 85-97:
- the reply is written to the findings file;
- the run is `done` when no JSON outcome ends the reply;
- the run is `broken` only when the reply is empty.

So the decision does not describe how the adapter reads a review node. The fix is a later adapter decision, or an addition to 0003, naming this case.

### f2 Minor observation: the restated graph-runner module cannot state the conditions of the lines the adapter says it realises
- item: i1317
- where: adapters/langgraph/spec/modules/graph-runner.md:14
- **The claim:** `spec/index.md` says the adapter realises graph-runner#r1 to graph-runner#r10.
- **What is missing:** the restated module has no graph transition, precondition, fan-out, read object, forwarded referent or replied reason.
- **Why it matters:** r1 to r10 are conditioned on all of these, and the realisation lines r1 to r7 cannot reach them. The adapter's own lines say nothing of routing, fan-out or the refusals (r7 to r10). Those are left to adapter decision 0001 and the code.

This is the gap of b551, which the item says still stands (no check that the adapter answers each port line), so it does not hold the merge. It is worth a backlog idea when that gap is taken up.

### f3 Minor observation: the contract types `is_error` as text, and the adapter never reads it
- item: i1317
- where: adapters/langgraph/provider/missingmass.io/shopsystem/claude-cli/2.1.340/contract.toml:254
- **The type:** the contract's final result types `is_error` as `(text)`, but the term names a boolean ("whether the run ended in an error").
- **The unread value:** print#r3 relies on the result saying whether it is an error, but `run_agent` never reads `is_error` (`spec_program_runtime_nodes.py:58-69`). An error result with no JSON outcome comes out as `broken` ("no JSON reply"), with no word that the CLI reported an error.

When the contract is run against the CLI (i1319), either type the field correctly and read it, or drop it from what the adapter relies on.
