---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-296/review-1
kind: review
batch: batch-296
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/318
head: b6034256137e802e96dfbc5f66e7b854d46e3743
range: 09a93dd5befcc6b704a314bd8a4b30b1b2ac22fe..b6034256137e802e96dfbc5f66e7b854d46e3743
result: clean
---

# batch-296 review 1

## Verdict

The batch builds all eight of i1270's lines: review's `task not done`, `kept change citing no item`, `conflicting kept change` and `batch with no base merge`, and done's `chore breaking`, `file outside the chore`, `kept change touching a feature` and `Python file adding a layout path`. Each refusal now prints its reason beside what it named and carries it as the Refused's `reason`. The retired lines' scenarios were replaced, each with one more assertion: world_refusal's `names` handler checks that the reason is in the output. No scenario lost an assertion. Every run in `## Runs` passed. Two minor observations, nothing to fix now.

## Findings

### f1 Minor observation: the conflict refusal's structured names hold only the item, not the file or the other items
- item: i1270
- where: plugin/scripts/batch_review.py:111
reviews#r26 says the refusal names the file, the item and every item whose kept change conflicts with it. The printed text does all of this: batch_merge.py:195 writes `<path> conflicts between <item> and <others>`, and `_merge` wraps that text. But the Refused's `names` is only `["item:%s" % item.name]`. A program that reads `names` instead of the text will not see the file or the other items. The other refusals in the change put everything they name into `names`, for example `file:` for each path at backlog_chore.py:215 and both the layout path and the Python file at batch_tasks.py:208. So r26 is met in what is printed, and the structured payload is incomplete. Hardening: have batch_merge's Refused carry the conflicting paths and items, and pass them on in `names`.

### f2 Minor observation: every merge refusal is reported as `conflicting kept change`
- item: i1270
- where: plugin/scripts/batch_review.py:109
`_merge` catches every Refused that `batch_merge.merge` raises and labels it `conflicting kept change`. That includes the `does not merge: exit N` case at batch_merge.py:175, where git's merge failed without a conflict on a named path. Nothing does this today, but a program would treat a git failure like this as a conflict between items. The `_merge` docstring also still cites the retired `reviews r8` (line 102), not r26.
