---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-236/review-1
kind: review
batch: batch-236
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/258
head: a7fb99a5b7d95f417f1c68de104f90cfb00e239f
range: 15f23a7140dcdeee09c892869556da79ca4b2bb0..a7fb99a5b7d95f417f1c68de104f90cfb00e239f
result: clean
---

# batch-236 review 1

## Verdict

The batch builds both items. b1121's hook now names only the open items: the first 50 in the backlog's rank order (`ordered` covers every item status), every batch that is not `merged` or `abandoned`, and a closing line that gives the names command for the rest. That meets items r79 to r83. r29 is retired correctly, and the scenarios were rewritten by `shop features generate`. The code-map and Implementation rows were updated, and no test was weakened:
- The changed assertions in `test_the_names_hook_is_fast` follow from r80, r81 and r83.
- So does the changed setup in `test_the_hook_says_why_before_the_table`.
- In `test_names_hook_handlers.py`, the counter-example check now uses `work names` as its stand-in.

b1133's README sentence matches what the reporting-an-issue skill does: a report is posted only on the person's yes to its draft. Its test checks that sentence. No finding needs fixing now; there is one observation.

## Findings

### f1 Minor observation: the command reference still describes the old names hook
- item: b1121
- where: plugin/docs/reference/commands.md:487
The `--hook` bullet of `shop work names`, and the Hooks table row at line 1995, still say the hook prints "the table" of every item and batch. It now leaves out delivered, refused and withdrawn items and merged or abandoned batches, lists at most 50 items, and ends with a line naming `python3 <scripts>/shop work names` for the rest. `spec/capabilities/conversation.md` and the code map were updated; the user-facing reference was not. Fix: say the same in the `--hook` bullet, and add a CHANGELOG entry at release.
