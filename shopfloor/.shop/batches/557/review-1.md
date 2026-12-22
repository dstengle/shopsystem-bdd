---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-557/review-1
kind: review
batch: batch-557
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/611
head: e132ddf29c0f820545ebcf73129fb30565a683fa
range: 3c331c70d55240544c549b16b8f5cee2aed82594..e132ddf29c0f820545ebcf73129fb30565a683fa
result: fix-now
---

# batch-557 review 1

## Verdict

The batch builds the listed lines of both items. One finding to fix: the design-decisions that a slice run or a context run writes are still numbered and committed with no lock of writes, against U24, which i1893 adds. One observation.

## Findings

### f1 Important fix now: a design-decision written by a slice run or a context run takes no lock of writes
- item: i1893
- where: -
i1893 adds U24 to spec/universal.md (a service that keeps a kept change keeps the concurrent change). Its title promises that no two things get one number, and its note asks for the lock "in every command that writes the shop". The changelog says the same of "any other command that writes the shop".

The risk I checked was a caller that reaches `shop_files.committed` outside `shop_writes.alone` and `held`. I found two, both calling `decision_write.write` directly:

- `plugin/scripts/product_questions.py`, `ask_about_slice`, reached from `product_run` by `shop spec mark` and `shop spec pursue`.
- `plugin/scripts/context_questions.py`, `ask_about_transaction`, reached from a context run.

`shop spec` wraps only `publish`, `obtain` and `decisions`, so neither path holds the lock. `decision_write.write` reads `next_number(root)`, renders, then writes the file and the whole of `index.md`. `shop_files.committed` takes only the shared lock, and only around the commit.

Two such writes at once, or one beside a `shop work decision`, can therefore take the same decision number. Each writes `index.md` from its own reading, so one's row can be lost too. `spec pursue` runs its slices as threads of one process, so this can happen inside a single command. The batch did wrap the same runs' item writes (`context_ports.shape`, `context_integration.remedy`), so these two were missed. This is from reading the code; I ran nothing.

Fix: hold `shop_writes.held(root)` inside `decision_write.write`, from before the id and number are read to the commit. A thread that already holds the lock goes on, so `shop work decision` is unaffected. Do not hold it around the wait for the person's answer. Add a test to `tests/scripts/test_shop_writes.py` that writes several decisions at once through `decision_write.write` and finds a number for each and every row in the index.

### f2 Minor observation: founding contexts from two context folders at once can lose a shop file entry
- item: i1893
- where: shopfloor/plugin/scripts/shop_writes.py:40
`alone` holds the lock of the one bounded context at `args.root`, but `shop work context keep <id> --project <folder>` also writes the shop's own `shop.toml`. `shop_project.founded` reads that file with `shop_layout.read(top)`, adds its entry and writes the whole file back.

Run at the same moment from two different context folders, the two commands hold two different locks. Both can read the same `shop.toml`, and the second then writes over the first's entry. I read this in `plugin/scripts/shop_project.py` and ran nothing. It is a rare use that none of the batch's listed lines names. A fix would hold the shop folder's lock for that write, as `product_use_case.change` does for the product file, with one order for taking the two locks.
