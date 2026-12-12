---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-384/review-1
kind: review
batch: batch-384
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/405
head: aaa69470b96cd92ff5dae59e9f9e1a4fbb2e4e89
range: 74fdc91052cf1870d97c86b27de0c45a46e8db93..aaa69470b96cd92ff5dae59e9f9e1a4fbb2e4e89
result: clean
---

# batch-384 review 1

## Verdict

The batch builds the three lines of i1539 (pages r7, r8 and r9), and no test is removed or weakened. There is nothing to fix before the merge. Two observations are recorded: the lint run that now fails, and the statuses of an item whose lines are linked.

## Findings

### f1 Minor observation: the lint check fails on an argument the batch did not write
- item: i1539
- where: -
`tools check --base` is `failed` at the head and `passed` at the base, on one line of its output:

```
plugin/scripts/spec_page_server.py:43: unused variable 'args' (100% confidence)
```

The line is `def log_message(self, *args)`, the override of the standard library's `BaseHTTPRequestHandler.log_message`. `change.diff` does not touch it. The check lints only the Python files that differ from the base, so it reports the argument now because the batch edits another part of the same file. I checked two things:

- `plugin/scripts/request_forward.py:98` has the same override.
- `batch_lint.py`, the lint `work batch done` runs, counts a finding as added only when the base gives the file no such finding, so this one is not counted against the batch.

Nothing behaves wrongly, but every later batch that touches this file will see the same failure. A fix is to name the argument so that vulture skips it (`*_args`), here and in `request_forward.py`.

### f2 Minor observation: an item's lines are linked only once it is in a batch or delivered, which r8 and r9 do not say
- item: i1539
- where: shopfloor/plugin/scripts/spec_page_html.py:17
r8 and r9 say "While an item holds a requirement", with no status. The code reads an item's own lines only when its status is `in-batch` or `delivered`:

```
APPLIED = ("in-batch", "delivered")
```

The risk I checked was a requirement wrongly left without its link. The restriction looks right in practice. An item not yet in a batch carries provisional ids, and the specification may since have given the same id to another requirement, so linking them could lead to the wrong one. For example, the shaped item i1516 writes `batches` r396 and r397, ids that `plugin/scripts/batch_route.py` already cites for the resumed batch's decisions. `test_a_requirement_of_no_known_item_still_opens` covers the behaviour, and `commands.md` states it for the item's page.

The lines themselves do not say it, so a reader of the specification would expect a link from a shaped or ready item too. If the rule is meant to last, a later item could write it as a requirement line with a new id.
