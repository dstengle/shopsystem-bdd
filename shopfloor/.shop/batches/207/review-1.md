---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-207/review-1
kind: review
batch: batch-207
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/228
head: 34f02b5abd550e853524f206ca672c26f2ee9cab
range: 1a21c650e53633718949ccf424190c3220b29c8b..34f02b5abd550e853524f206ca672c26f2ee9cab
result: clean
---

# batch-207 review 1

## Verdict

The batch builds product#r96 and product#r97 as written, and the three chores do what their checks and notes ask. Nothing to fix now. One check fails at the head but passed at the base, on a line the batch did not write. Everything here was found by reading; I ran nothing.

## Findings

### f1 Minor observation: `tools check` fails at the head on an unused lambda parameter in a file the batch touches
- item: b988
- where: tests/scripts/test_product_outside.py:64
The run of `python3 scripts/tools check --base 1a21c650e...` says failed at the head and passed at the base. The line of its output that shows why:

```
tests/scripts/test_product_outside.py:64: unused variable 'ctx' (100% confidence)
```

The risk was that the batch brought the unused variable in. I verified it did not. The line is the `traced` fixture's `lambda ctx, job: []`. It is outside every hunk of the change, and the base checkout holds the same text at line 43. The check reads only the Python files changed since `--base`, so the base run did not read this file, and the batch's edit to it for r96 and r97 brought it into scope. No behaviour is wrong, so it does not hold the merge. Any later batch that touches the file will see the same failure. Fix: rename the parameter `_ctx`, since `serving` is presumably called with positional arguments.

### f2 Minor observation: the upgrade page still tells the reader to put two groups' lines in one group
- item: b985
- where: docs/upgrading.md:505
b985 corrects the statement that a group may hold several lines in `docs/concepts.md`, `docs/reference/capability-file.md`, `docs/reference/commands.md` and the shaping-items skill. The note on an item refused for `v15n` on this page still says the opposite:

```
put the two groups' lines in one group
```

`v15l` in `scripts/model.lp` is the rule "a group has more than one statement", so following that advice leads to a second refusal. The page is outside b985's chore files, and the sentence is in the notes of an older release, so the batch did not break it. Fix, in another item: say to join the two lines into one, `shall A and B`, as capability-file.md now does.
