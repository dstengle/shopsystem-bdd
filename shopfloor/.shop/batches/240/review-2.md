---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-240/review-2
kind: review
batch: batch-240
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/262
head: 27ba3b8dbd1f9ab82d457e258b93a7fe2849cd6a
range: 8119590b0e69f1c1b465c55d3da54c5b32eafbad..27ba3b8dbd1f9ab82d457e258b93a7fe2849cd6a
result: clean
---

# batch-240 review 2

## Verdict

The fix commit 1e8d2c1aa fixes f1. `take_in_to` now looks the item up with `find`, adds the shaping note with `with_note` and `text_line`, and commits it under its own `work take in to` message. Nothing in that path calls `_open`, so the note is kept and the item is linked whatever the item's status, as `items#r102` asks. A missing item is still refused by `find`, naming it. commands.md and the code map row now say "whatever its status", and the refusal sentence is gone. The only change to `work answer` is its usage text, which shows both forms. That changes no outcome, so it is not code a line would have to ask for. All runs passed at Head and at the base. The change is 3 files, +14 -9, well under the limit. No test was removed or weakened. One observation, which does not hold the merge.

## Findings

### f6 Minor observation: no test pins take in to on an item that is not open
- item: b1093
- where: tests/scenarios/backlog_handlers_review.py:94
The `work take in to` scenario step runs the command with whatever item the scenario gives. The fix adds no case where that item is `in-batch`, `delivered`, `refused` or `withdrawn`, the case f1 was about. If a later change puts the open-item refusal back, for example by routing the note through `backlog_note.note` again, no test will fail. I checked by searching tests/ for `take in to` / `take_in_to`: the only hits are this step and the skill test's command list. Suggested hardening: add one scenario, or one script test, that takes a report in to an `in-batch` item and checks that the note is under `## Notes` and the item names the report.

## Earlier findings
- f1: fixed
