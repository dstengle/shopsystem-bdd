---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-301/review-1
kind: review
batch: batch-301
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/323
head: 1e0da9194cda84abdfd59a366f483c29f3cb57ed
range: 559d0a3c5cf528b93ccfc0650039a2fc0fe9dc9a..1e0da9194cda84abdfd59a366f483c29f3cb57ed
result: fix-now
---

# batch-301 review 1

## Verdict

The batch builds all six requirement lines of i1287 and i1288. The `tools check` run fails at Head and passed at the base: ruff reports an unsorted import block in a test file that i1288 added. That is one finding to fix. There is also one hardening observation.

## Findings

### f1 Important fix now: tools check fails at Head on ruff I001 in the new reply test
- item: i1288
- where: tests/scripts/test_spec_program_reply.py:5
The `python3 plugin/scripts/tools check --base 559d0a3c5` run in `## Runs` is `failed` at Head and was `passed` at the base. Ruff is the only part that fails:
```
tests/scripts/test_spec_program_reply.py:5:1: I001 [*] Import block is un-sorted or un-formatted
```
Commit 6b4d7f4f7 (i1288) added this file. It puts `import pytest` in one block and `import spec_program_runtime as rt` / `import spec_program_runtime_nodes as nodes` in another, separated by a blank line. Ruff's import sorting wants one block here: `test_spec_program_prompt.py` passes with its `spec_program_*` imports in a single block, so ruff seems to class these modules as third-party, the same as `pytest`. As long as this stands, the batch's own check gate stays red. Fix: run `ruff check --fix` on the file (or join the two blocks) on i1288's branch, and rerun `tools check`.

### f2 Minor observation: any agent node after a node whose reply ends in a path to a file with a `Findings file:` line writes its reply there
- item: i1288
- where: plugin/scripts/spec_program_runtime_nodes.py:72
`findings(state)` does not check which node ran before. It reads the last non-empty line of the previous node run's content as a path under CONTEXT, and if that file has a `Findings file:` line, the agent's reply is written to the path that line names. In practice only `batches.brief` is followed by `reviews.review` in `batches.run`, and `test_an_agent_run_after_a_node_that_wrote_no_review_brief_keeps_nothing` covers a brief with no such line. Even so, a graph in which another node's reply ends with the path of some document quoting a `Findings file:` line would have an unrelated agent's reply overwrite that file. Hardening: key it on the node that wrote the review brief (the `batches.brief` operation, or the `last` operation), not on what the file contains.
