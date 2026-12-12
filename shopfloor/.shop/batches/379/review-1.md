---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-379/review-1
kind: review
batch: batch-379
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/400
head: 37c7247885401c6b0c713c0361527e4f931624db
range: 1325e664e80b060bf87753c346aa6b632eba1bca..37c7247885401c6b0c713c0361527e4f931624db
result: fix-now
---

# batch-379 review 1

## Verdict

Six of the seven lines are built. The batches lines r446 to r450 match what `batch_laid` and `batch_start` do, handoffs#r10 holds, an entry is on one context request, and `EXPECTED` is empty. One finding to fix: directives#r14 is now an If line, so it takes precedence over r5, but `promote` still applies r5 first. All the runs passed, and the size is under the limit. The runs given do not include `spec logic` or the pytest suite, so I did not verify that the live spec has no L1 finding left.

## Findings

### f1 Minor fix now: promoting a directive that is not live to an item that does not exist names the directive, not the item
- item: i1521
- where: plugin/scripts/directive.py:198
directives#r14 says: if a session promotes a directive to an item that does not exist, the service refuses the request and names the item. It puts no condition on the directive's status. The batch retired r6, a When line, for this If line so that it takes precedence. By R9 of `plugin/grammar/language.md`, an If line's response replaces that of a When line on the same trigger, here r5 (a directive that is not `live`: refuse and name the directive).

The code has the opposite order:

```
found = _live(root, name, "promote")
if not target_exists(root, target):
    raise Refused("%s does not exist: ...
```

The risk I checked was both conditions holding at once. With `directive-1` dropped and no item `i999`, `shop work promote directive-1 --to i999` raises in `_live` with "directive-1 is dropped, not live; ...". The item is never named, which is the answer of r5 and not of r14. I read this in the code and did not run it. The order is older than the batch, but the batch builds the line that settles the precedence, and it changed no code for it. `spec logic` does not report it, because it takes the precedence as stated.

The scenario g14 does not catch it, since its directive is live.

Fix: in `promote`, find the directive, refuse a target that does not exist, and only then refuse a directive that is not live. Add a script test that promotes a dropped directive to a missing item and asserts that the refusal names the item. The scenario of r5 is not affected, because its world writes the item before the promotion (`tests/scenarios/conversation_handlers_directives.py`, lines 151 and 152).

### f2 Minor observation: nothing checks that a row of EXPECTED names a backlog item
- item: i1521
- where: tests/scripts/conftest.py:28
The item's title says an accepted contradiction is an item of the backlog, never only a row of this file. The change states that rule only in the docstring and in a comment. `test_every_known_finding_still_fires` in `tests/scripts/test_revision_done.py` checks only that each row's finding still fires, so a later row whose why is a bare question would pass, as the fifteen removed ones did. No requirement line asks for the check. A short assertion that each why holds an `i<n>` or `b<n>` with a file in the backlog would hold the rule.

### f3 Minor drop: one docstring line is not rewrapped
- item: i1521
- where: tests/scenarios/batches_handlers_cross_retires.py:4
The reworded docstring leaves one line much longer than those around it. Ruff passes, so this is only polish.
