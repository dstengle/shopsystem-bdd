---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-433/review-1
kind: review
batch: batch-433
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/451
head: b642b38c84efbd48fe6d14a588f35cf2f7f51ba9
range: 00cee6a4ea48f2a2bf3e441806e74cecb78d86ca..b642b38c84efbd48fe6d14a588f35cf2f7f51ba9
result: clean
---

# batch-433 review 1

## Verdict

The batch builds every requirement line of i1632. The pick leaves out each ready item that has neither its own go-ahead nor a marked product feature, and names it with the command that would let it in (r478–r484). Mark and unmark of a product feature are built, with refusals for a feature the product does not hold (r111–r114). An item's go-ahead can be given and withdrawn (r150, r151). A split item keeps its product feature through `dataclasses.replace` (r152), and a follow-up takes the feature of the item it follows up (epics r42). The retirements of r168, r194, r224 and r447–r449, and of r241–r243 with no replacing line, match the item. The tests removed went only with those retired lines. All checks passed, and passed at the base too. No finding holds the merge; four observations are recorded.

## Findings

### f1 Minor observation: the change is over the review limit
- item: i1632
- where: -
`## Size` gives 55 files, +1474 −680, against a limit of 1000 changed lines. All of it is i1632, which the item rated large. Most of the volume is two things:
- the regenerated `features/batches.feature` and `grammar/corpus/spec/batches.md`, from the six allocating lines replaced and r241–r243 retired;
- the new handlers and code: `backlog_go_ahead`, `batch_go_ahead`, `product_mark_cli`, and the scenario handlers for go-ahead, mark and follow-up feature.

The item's own note suggested splitting it, with mark/go-ahead first and the gate and retirements after.

### f2 Minor observation: epic_flow's module docstring still calls a started epic the go-ahead
- item: i1632
- where: shopfloor/plugin/scripts/epic_flow.py:3
The batch rewrote this docstring's follow-up sentence, but lines 1–3 were left saying "being in a started epic is the person's go-ahead". They also still present `batch item` as a step a session takes without asking. Under decision 0213 and the retirement of r241–r243, `work batch start` now leaves out an item of a started epic that has neither its own go-ahead nor a marked feature. So the flow step `batch item` can name an item the batch will not take. Fix: say that being in a started epic orders the work but is no go-ahead.

### f3 Minor observation: breaking-down-an-epic still says a started epic's items are built without asking
- item: -
- where: -
`plugin/skills/breaking-down-an-epic/SKILL.md:40`, a file the change does not touch, still says to "build them as the batches do. Of a started epic every item flows without asking the person (decision 0185)". The batch updated the matching step of shaping-items' SKILL.md, but not this one. A session that follows this skill will start a batch that leaves those items out, and get no pointer to `shop work go-ahead` or `shop spec mark feature`. I looked for other skill text with the same claim (searched for "started epic … go-ahead" and "readying an item is the decision"); this was the only other place.

### f4 Minor observation: a split item inherits the parent's go-ahead too
- item: i1632
- where: -
`backlog_split.py:85`, which the change does not touch, builds the new item with `dataclasses.replace(item, …)`. That copies the new `go_ahead` field as well as `feature`. Splitting an item that has `go_ahead: granted` therefore gives the split-off item `go_ahead: granted` without the person granting it. r152 asks only that the product feature be carried over. The parent and its split were one piece of work when the person approved it, so carrying the go-ahead over is defensible. Still, no line says so, and the gate reads it. Either clear `go_ahead` in the replace, or write it down as intended.
