---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-299/review-1
kind: review
batch: batch-299
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/321
head: 1da98dd01eb3e204ae5be3a242e24b2044d26d4d
range: 0b39fbeddc8087e2a7a7195b69c8d12eb43c9f6e..1da98dd01eb3e204ae5be3a242e24b2044d26d4d
result: fix-now
---

# batch-299 review 1

## Verdict

The batch builds all three items' lines. There is one finding to fix: i1283 left the vocabulary's definition of the graph adapter contract form unchanged. The item's own notes ask for that change, and r40 refuses contract lines by that definition. Two observations follow.

## Findings

### f1 Minor fix now: the graph adapter contract form still names only command and agent
- item: i1283
- where: spec/vocabulary/specification.md:418
i1283's notes say: "its batch adds the agent's permission mode and allowed tools keys to the form and to the contract check, so a node binding with them is no contract line out of the form". The batch changed the contract check (`spec_program.granting`, plugin/scripts/spec_program.py:441). It did not change the form. The vocabulary entry still reads:

```
The form of the graph adapter contract: TOML in UTF-8 whose `nodes` binds each operation to a `command` or an `agent` and whose `reads` binds each object to ...
```

r40 refuses "a contract line that does not conform to the graph adapter contract form". So the spec now says that a node binding with `permission_mode` or `allowed_tools` is out of the form, while the code accepts it. The code also now refuses a command binding that grants them, and the form says nothing about that refusal either. The spec and the code disagree on the very line that r40 checks.

Fix: in i1283's specification vocabulary, reword the entry so that a node binding's `agent` may carry a `permission_mode` (text) and `allowed_tools` (a list of text), and a `command` binding carries neither. Then rebuild the specification so that spec/vocabulary/specification.md holds the new entry.

### f2 Minor observation: a run refused at a node drops the trace and cost of the nodes that already ran
- item: i1289
- where: plugin/scripts/spec_program_source.py:37
`main` now wraps `build().invoke(...)` in the `except Refusal` that r44 uses. When the router raises the r50 refusal after some nodes have run (agents included, with their cost), the program prints only `{"outcome": "refused", "errors": [...]}`. The state's `trace` and `cost` are lost, though they are what show which nodes ran before the untaken outcome and what they cost. No line asks for them, so this does not hold the merge. One way to keep them: have the router carry them on the `Refusal`, or print the last state beside the errors.

To reproduce: build a program whose agent node ends `failed` after a script node ends `done`, with no transition leaving the agent node on `failed`. The output names the agent node and `failed`, but has no trace and no cost.

### f3 Minor observation: the scenario runs that check the new and reworded scenarios are not in the brief's runs
- item: -
- where: -
`## Runs` gives the size, lint, features and decisions checks, but no pytest run. So the brief does not show these passing:
- the reworded batches scenarios g281 and g282, including new Givens such as `a proposed change p1` and `no review finding is on the proposed change p1` in the batches_handlers_run_exit groups;
- the new graphs scenarios g48, g49 and g50;
- the new unit tests in tests/scripts/test_spec_program.py and tests/scripts/test_spec_program_runtime.py.

The g50 scenario runs the written program in a subprocess with the real LangGraph. LangGraph is installed in this environment (~/.local/lib/python3.11/site-packages/langgraph), but nothing in the brief shows the run passed. Nothing was checked here beyond reading the handlers: the run_exit FACTS do not list `("GivenK", "pull request")`, the key that `a proposed change p1` takes once requested_words.py rewords it.
