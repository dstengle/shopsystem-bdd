---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-330/review-2
kind: review
batch: batch-330
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/351
head: 67676d00d4f344d5fb39b733a80d453ed140910b
range: 4d93a81f2737f18b1eb85a4c0f6123a9e24b11a9..67676d00d4f344d5fb39b733a80d453ed140910b
result: clean
---

# batch-330 review 2

## Verdict

The fix makes the adapter spec say what the code does, so f1 is fixed. There are no new findings.

## Findings

None.

## Earlier findings
- f1: fixed. Commit 3ff74a0b1 lists r9-r13 in the `unbuilt:` field of `adapters/langgraph/spec/capabilities/langgraph.md`. The lines themselves are unchanged, so no requirement is edited in place. The capability's Purpose now says the runtime reads nothing until i1384 retires those lines. The commit deletes the helpers nothing called (`reading`, `taking`, `relations`, `refers`, `compared`, `orders`, `condition`, `unread`, `unreturned`, `_items`, `UNREAD`, `UNRETURNED`), their tests in `test_spec_program.py` and the whole of `test_spec_program_cmp2.py`. It marks adapter decision 0007 "accepted, no longer carried out". It updates the code-map rows for `spec_program.py` and `test_spec_program.py` and drops the row for the deleted test file. Risk I checked: a caller of a deleted name left behind. A search of the tree for those names finds only `spec_program.unreturned`, cited in the Context section of decision 0007, which is now marked no longer carried out. That is history, not a call. Vulture, ruff, import-linter, `features generate --check` and `features bindings --unbound` all pass at `Head:`. The deleted tests covered only code this batch removed on purpose, which is the fix f1 asked for, so they do not count as weakened tests.
