---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-310/review-1
kind: review
batch: batch-310
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/332
head: 040e7972b5e63a3084ed57f50ec5c8dd493df007
range: 0b43ee8876c564e74000582e033d3d2c12e1c80a..040e7972b5e63a3084ed57f50ec5c8dd493df007
result: clean
---

# batch-310 review 1

## Verdict

The batch builds both items. i1318's graphs#r63 is built: `spec compile --target graph --operation <op>` now refuses an operation that does not take a member line's shared referent, through the new `spec_graph_taken.untaken`. Scenario g63 binds it on the graph target, and the fifteen lines are retired in the capability, cli.toml, the corpus, the model and the vocabulary. i1319 lays down its chore files, and its unit test pins `run_agent`'s new `is_error` read. Nothing needs fixing now. There are five observations: an untested langgraph compile path, a check that passes on a skip, contract wording that doesn't match itself or the feature, and the size.

## Findings

### f1 Important observation: spec compile --target langgraph keeps code that no line specifies and almost nothing tests
- item: i1318
- where: plugin/scripts/spec_program.py:49
The batch deletes `graphs_handlers_wrapped_program*.py`, which were the only tests of most of the langgraph compile. The item allows this. Those scenarios checked:
- a node for each requested operation, and an edge for each member line (r27, r28);
- what each node invokes (r31, r32);
- refusing an operation with no node binding (r33, `UNBOUND`);
- refusing an attribute that no read binding supplies (r35, `UNREAD`);
- refusing a read binding that supplies nothing (r45);
- fan-out and forwarding (r52, r53), and agent prompts (r55, r56).

`spec compile --target langgraph` and spec_program.py stay as they were. I looked at tests/scripts/test_spec_program.py: it has unit tests only for r40's malformed contract, `takes`/`untaken` and grants. No test covers the `unbound`, `unread` or r45 refusals, or the program's nodes, invokes and prompts. The item's notes say r33, r35, r40 and r45 have no home in adapters/langgraph/. Until the adapter spec gets realisation lines or decisions for them (i1320 waits on this item), that behaviour can regress without any test failing. Fix: a follow-up item that writes those refusals as the LangGraph adapter's lines, with scenarios or unit tests.

### f2 Minor observation: the chore's check passes without running anything where claude is absent or logged out
- item: i1319
- where: tests/scripts/test_claude_cli_contract.py:28
The `claude` fixture calls `pytest.skip` when `claude` is not on the PATH or has no credentials. pytest exits 0 when every test is skipped, so the chore check passes without the contract ever being run against the CLI. The two `grep`s only show that text is present. The brief's `## Runs` has no record of this check, so nothing shows it ran with claude installed. Fix, if the check is meant to be evidence: have the check fail on all-skipped, e.g. with `-rs` and a "skipped" guard, or keep the provider run's output.

### f3 Minor observation: the Claude CLI contract states two versions and leaves `dontAsk` out of the permission modes
- item: i1319
- where: adapters/langgraph/provider/missingmass.io/shopsystem/claude-cli/2.1.340/contract.toml:7
The new header comment says the contract was "run against 2.1.341 as installed". The `the Claude CLI` term and `version` still say 2.1.340. The `permission mode` term lists only "default, acceptEdits, plan or bypassPermissions", yet the scenarios in claude-cli.feature and adapter decision 0005 rely on `dontAsk`. Fix: name the version the run was made against in one place, and add `dontAsk` to the term.

### f4 Minor observation: the error scenario does not check the exit 1 the contract now states
- item: i1319
- where: adapters/langgraph/features/claude-cli.feature:66
The `final result` term now says the CLI "exits 1 on a final result whose `is_error` is true". This is a change from the item's note, which said it exits 0 either way. The scenario "A run that ends in an error is a final result whose is_error is true" checks neither exit, so that part of the term is not run against the CLI. Fix: add `And the Claude CLI exits 1`, or drop the exit claim from the term.

### f5 Minor observation: the change is over the size limit
- item: i1318
- where: -
The change touches 26 files, +395 -1322, against a limit of 1000 changed lines. Most of it is i1318: the retired scenarios in features/graphs.feature, their corpus entries in grammar/corpus/spec/graphs.md, the five deleted `graphs_handlers_wrapped_program*.py` handlers, and the model and vocabulary cuts. Nearly all of it is removal.
