---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-456/review-2
kind: review
batch: batch-456
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/489
head: 6d23db29d456670dfd09a9cb1c36db16a3670dec
range: ec6721d88abfedb6d1b2ec1d04a0c4cc8f894a9c..6d23db29d456670dfd09a9cb1c36db16a3670dec
result: fix-now
---

# batch-456 review 2

## Verdict

The fix takes `product.locate` out of the CLI contract, but i1679's `### cli adapter` block still withholds it. The fix is only half done, so f1 is not fixed. The other commits since the last review are the specification rebuild and the re-laying of i1699 and i1679. They only move `w_unnamed_object` and the `unbuilt: []` lines back and forth, and add nothing new to the net change. Every run passed, at Head and at the base.

## Findings

None.

## Earlier findings
- f1: not fixed: commit 85e9f392b changes only `spec/adapters/cli.toml`, which no longer lists `"product.locate"` under `[unexposed]`. Its subject says it also takes the entry out of i1679's cli adapter block, but it does not. In the Tree, `.shop/backlog/i1679.md:54` still reads `withheld: [product.locate]` under `### cli adapter`, and so does the base checkout's `.shop/backlog/i1679.md`. I checked the risk this leaves in `plugin/scripts/backlog_adapter.py:200-217`. `lay` writes every operation in `block.withheld` into the contract's `[unexposed]` with `adapter_tables.listed(..., ident, True)`. So the next time the specification is rebuilt with i1679 (a later fix round, or the base-merge rebuild), the entry for an operation no model holds goes back into the contract. The item also still withholds an operation its model lines do not specify, which is the case the batch's r172 refuses at `work ready`, and the reshaping note at `.shop/backlog/i1679.md:24` still says no option exists to take it out. Fix: on i1679's branch, run `shop work line i1679 --drop-adapter product.locate`. The block is left empty, so it goes. Leave `spec/adapters/cli.toml` as 85e9f392b left it.
