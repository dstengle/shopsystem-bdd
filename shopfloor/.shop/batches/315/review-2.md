---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-315/review-2
kind: review
batch: batch-315
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/337
head: 0ce8622d7e34ae6a0de262befcc83dcb8d203d62
range: c892f4185a27b1fa846e415957105fe678cfccf7..0ce8622d7e34ae6a0de262befcc83dcb8d203d62
result: clean
---

# batch-315 review 2

## Verdict

All three earlier findings are fixed. The re-review raises no `fix now` finding. There are two observations: one on how the f2 fix maps pytest's usage error, and one on the word "program" in the new code-map row.

## Findings

### f6 Minor observation: a pytest usage error is said broken and exits 1, where decision 0156 makes bad usage exit 0
- item: i1341
- where: plugin/scripts/features_test.py:92
`OUTCOMES` maps only pytest's exits 0, 1 and 5. Every other exit is `broken`, and `run` returns 1 for it. That includes pytest's 4, its command-line usage error, which pytest also gives for a path that does not exist. So `shop features test tests/no_such_file.py` or `shop features test --no-such-option` says `outcome: broken` and exits 1. The new test `test_a_run_pytest_cannot_make_is_broken` pins this down.

Decision 0156 says a command exits 0 on "a refusal, a failed check and bad usage included". `adapter_cli_respond.run` (lines 82-89) treats argparse's usage error as `refused` and exits 0. Under decision 0181, shop-ci would read this case as 2 (broken) where it should read 1 (refused). The earlier finding f2 suggested `broken` for any pytest error, so this mapping follows that suggestion.

Fix, if wanted: map 4 to `refused` (exit 0) and keep 2 and 3 as `broken`. Change the test to match.

### f7 Minor observation: the new code-map row still uses the word "program" for a compiled graph
- item: i1336
- where: docs/reference/code-map.md:647
The person asked, in the request relayed with this review, how the term "program" is going to be retired. The row this fix adds says "a langgraph program's state atom" and "in a program's source run alone". The item's title and its neighbouring rows (`test_spec_program_*`) use the same word, and so do the file names. No judgement decision in force retires the word yet, so this does not hold the merge.

The rename would be a work of its own, like decision 0153 retiring "area". It needs a design-decision naming the replacement term, then one item that renames the `spec_program*` modules and tests and their code-map rows, and rewords the live lines that use the word (each with a new id under decision 0085). The session should record that intention with `shop work idea` in this turn.

## Earlier findings
- f1: fixed
- f2: fixed
- f3: fixed
